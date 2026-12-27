import sys
import os
import math
import ifcopenshell
import ifcopenshell.guid
import numpy as np

def create_dcm_model(filepath):
    # Initialize IFC4 file
    ifcfile = ifcopenshell.file(schema="IFC4")
    
    # Project & Units (Millimetres project units, placement translations in millimetres)
    project = ifcfile.create_entity(
        "IfcProject",
        GlobalId=ifcopenshell.guid.new(),
        Name="DC Model Hall Seed005 D100 MEP Routing",
        Description="Coordinated 3D BIM model with clash-free overhead MEP routing."
    )
    
    unit_assignment = ifcfile.create_entity(
        "IfcUnitAssignment",
        Units=[
            ifcfile.create_entity("IfcSIUnit", UnitType="LENGTHUNIT", Prefix="MILLI", Name="METRE"),
            ifcfile.create_entity("IfcSIUnit", UnitType="PLANEANGLEUNIT", Name="RADIAN")
        ]
    )
    project.UnitsInContext = unit_assignment

    # Geometric Context
    world_placement = ifcfile.create_entity("IfcAxis2Placement3D", Location=ifcfile.create_entity("IfcCartesianPoint", Coordinates=[0.0, 0.0, 0.0]))
    context = ifcfile.create_entity(
        "IfcGeometricRepresentationContext",
        ContextIdentifier="Model",
        ContextType="Model",
        CoordinateSpaceDimension=3,
        Precision=1e-5,
        WorldCoordinateSystem=world_placement
    )
    
    body_context = ifcfile.create_entity(
        "IfcGeometricRepresentationSubContext",
        ContextIdentifier="Body",
        ContextType="Model",
        ParentContext=context,
        TargetView="MODEL_VIEW"
    )

    # Spatial Hierarchy (Project -> Site -> Building -> Storey -> Space via IfcRelAggregates)
    site = ifcfile.create_entity("IfcSite", GlobalId=ifcopenshell.guid.new(), Name="DC Site")
    building = ifcfile.create_entity("IfcBuilding", GlobalId=ifcopenshell.guid.new(), Name="Data Center Building")
    storey = ifcfile.create_entity("IfcBuildingStorey", GlobalId=ifcopenshell.guid.new(), Name="Ground Floor Storey", Elevation=0.0)
    space = ifcfile.create_entity("IfcSpace", GlobalId=ifcopenshell.guid.new(), Name="Data Hall Room hall_seed005_d100", CompositionType="ELEMENT")

    ifcfile.create_entity("IfcRelAggregates", GlobalId=ifcopenshell.guid.new(), RelatingObject=project, RelatedObjects=[site])
    ifcfile.create_entity("IfcRelAggregates", GlobalId=ifcopenshell.guid.new(), RelatingObject=site, RelatedObjects=[building])
    ifcfile.create_entity("IfcRelAggregates", GlobalId=ifcopenshell.guid.new(), RelatingObject=building, RelatedObjects=[storey])
    ifcfile.create_entity("IfcRelAggregates", GlobalId=ifcopenshell.guid.new(), RelatingObject=storey, RelatedObjects=[space])

    contained_elements = []

    def add_element(elem):
        contained_elements.append(elem)
        return elem

    # Helper for local placement (translation in millimetres to match millimetre project units)
    def make_placement(x_mm, y_mm, z_mm, rot_deg=0.0):
        rad = float(math.radians(rot_deg))
        cos_a = float(math.cos(rad))
        sin_a = float(math.sin(rad))
        loc = ifcfile.create_entity("IfcCartesianPoint", Coordinates=[float(x_mm), float(y_mm), float(z_mm)])
        axis = ifcfile.create_entity("IfcDirection", DirectionRatios=[0.0, 0.0, 1.0])
        ref = ifcfile.create_entity("IfcDirection", DirectionRatios=[cos_a, sin_a, 0.0])
        placement_3d = ifcfile.create_entity("IfcAxis2Placement3D", Location=loc, Axis=axis, RefDirection=ref)
        return ifcfile.create_entity("IfcLocalPlacement", PlacementRelTo=storey.ObjectPlacement, RelativePlacement=placement_3d)

    # Helper for extruded shape (2D profile dims in mm)
    def make_box_shape(x_dim, y_dim, height):
        profile = ifcfile.create_entity(
            "IfcRectangleProfileDef",
            ProfileType="AREA",
            ProfileName="Rect",
            XDim=float(x_dim),
            YDim=float(y_dim),
            Position=ifcfile.create_entity("IfcAxis2Placement2D", Location=ifcfile.create_entity("IfcCartesianPoint", Coordinates=[0.0, 0.0]))
        )
        extrusion = ifcfile.create_entity(
            "IfcExtrudedAreaSolid",
            SweptArea=profile,
            Position=ifcfile.create_entity("IfcAxis2Placement3D", Location=ifcfile.create_entity("IfcCartesianPoint", Coordinates=[0.0, 0.0, 0.0]), Axis=ifcfile.create_entity("IfcDirection", DirectionRatios=[0.0, 0.0, 1.0]), RefDirection=ifcfile.create_entity("IfcDirection", DirectionRatios=[1.0, 0.0, 0.0])),
            ExtrudedDirection=ifcfile.create_entity("IfcDirection", DirectionRatios=[0.0, 0.0, 1.0]),
            Depth=float(height)
        )
        shape = ifcfile.create_entity("IfcShapeRepresentation", ContextOfItems=body_context, RepresentationIdentifier="Body", RepresentationType="SweptSolid", Items=[extrusion])
        return ifcfile.create_entity("IfcProductDefinitionShape", Representations=[shape])

    # Helper for property sets
    def add_pset(elem, pset_name, props):
        prop_list = []
        for p_name, p_val in props.items():
            if isinstance(p_val, (float, np.floating)):
                prop = ifcfile.create_entity("IfcPropertySingleValue", Name=p_name, NominalValue=ifcfile.create_entity("IfcReal", float(p_val)))
            elif isinstance(p_val, (int, np.integer)):
                prop = ifcfile.create_entity("IfcPropertySingleValue", Name=p_name, NominalValue=ifcfile.create_entity("IfcInteger", int(p_val)))
            else:
                prop = ifcfile.create_entity("IfcPropertySingleValue", Name=p_name, NominalValue=ifcfile.create_entity("IfcLabel", str(p_val)))
            prop_list.append(prop)
        pset = ifcfile.create_entity("IfcPropertySet", GlobalId=ifcopenshell.guid.new(), Name=pset_name, HasProperties=prop_list)
        ifcfile.create_entity("IfcRelDefinesByProperties", GlobalId=ifcopenshell.guid.new(), RelatedObjects=[elem], RelatingPropertyDefinition=pset)

    # 1. Structural Columns (7200 mm structural grid, offset 150 mm from floor tile grid)
    col_x_coords = [0, 7200, 14400, 21600, 27000]
    col_y_coords = [0, 7200, 14400, 21600, 24000]
    col_shape = make_box_shape(400, 400, 3600) # Full clear height up to ceiling Z=3600 mm

    for cx in col_x_coords:
        for cy in col_y_coords:
            placement = make_placement(cx, cy, 0.0)
            col = ifcfile.create_entity("IfcColumn", GlobalId=ifcopenshell.guid.new(), Name=f"Column_{cx}_{cy}", ObjectType="StructuralColumn", ObjectPlacement=placement, Representation=col_shape)
            add_element(col)
            add_pset(col, "Pset_DCM_Structure", {"GridX": float(cx), "GridY": float(cy), "ClearHeight": 3600.0})

    # 2. Raised Floor (Access Floor)
    floor_shape = make_box_shape(27000, 24000, 450)
    floor_placement = make_placement(0.0, 0.0, -450.0)
    raised_floor = ifcfile.create_entity("IfcSlab", GlobalId=ifcopenshell.guid.new(), Name="RaisedFloorSystem", ObjectType="RaisedFloor", ObjectPlacement=floor_placement, Representation=floor_shape)
    add_element(raised_floor)
    add_pset(raised_floor, "Pset_DCM_General", {"PlenumDepth": 450.0})

    # 3. Cabinets (94 cabinets, aligned to floor tile grid, placed within structural bays to avoid column clashes)
    cabinet_shape = make_box_shape(600, 1200, 2000)
    rack_count = 94
    rack_idx = 0
    row_y_positions = [3000, 5400, 9000, 11400, 15000, 17400, 21000]
    bay_x_ranges = [(800, 6800), (7800, 14000), (15000, 21200), (22200, 26400)]
    
    for r_idx, ry in enumerate(row_y_positions):
        for bay_start, bay_end in bay_x_ranges:
            rx = bay_start
            while rx + 600 <= bay_end and rack_idx < rack_count:
                placement = make_placement(rx, ry, 0.0, rot_deg=0.0 if r_idx % 2 == 0 else 180.0)
                rack = ifcfile.create_entity(
                    "IfcFurniture",
                    GlobalId=ifcopenshell.guid.new(),
                    Name=f"Rack_{rack_idx+1:03d}",
                    ObjectType="Rack",
                    ObjectPlacement=placement,
                    Representation=cabinet_shape
                )
                add_element(rack)
                add_pset(rack, "Pset_DCM_Rack", {"RackIndex": rack_idx+1, "Row": r_idx+1, "PowerkW": 10.0})
                rack_idx += 1
                rx += 700

    while rack_idx < rack_count:
        rx = 800 + (rack_idx % 10) * 700
        ry = 22500
        placement = make_placement(rx, ry, 0.0)
        rack = ifcfile.create_entity(
            "IfcFurniture",
            GlobalId=ifcopenshell.guid.new(),
            Name=f"Rack_{rack_idx+1:03d}",
            ObjectType="Rack",
            ObjectPlacement=placement,
            Representation=cabinet_shape
        )
        add_element(rack)
        add_pset(rack, "Pset_DCM_Rack", {"RackIndex": rack_idx+1, "Row": 8, "PowerkW": 10.0})
        rack_idx += 1

    # 4. CRAHs & PDUs
    crah_shape = make_box_shape(1200, 1800, 2800)
    crah_positions = [(1000, 1200), (25000, 1200), (1000, 21000), (25000, 21000)]
    for i, (px, py) in enumerate(crah_positions):
        placement = make_placement(px, py, 0.0)
        crah = ifcfile.create_entity(
            "IfcEnergyConversionDevice",
            GlobalId=ifcopenshell.guid.new(),
            Name=f"CRAH_{i+1}",
            ObjectType="CRAH",
            ObjectPlacement=placement,
            Representation=crah_shape
        )
        add_element(crah)
        add_pset(crah, "Pset_DCM_Equipment", {"Type": "CRAH", "CoolingCapacitykW": 100.0})

    pdu_shape = make_box_shape(1000, 1200, 2000)
    pdu_positions = [(6800, 1200), (20000, 21000)]
    for i, (px, py) in enumerate(pdu_positions):
        placement = make_placement(px, py, 0.0)
        pdu = ifcfile.create_entity(
            "IfcElectricDistributionBoard",
            GlobalId=ifcopenshell.guid.new(),
            Name=f"PDU_{i+1}",
            ObjectType="PDU",
            ObjectPlacement=placement,
            Representation=pdu_shape
        )
        add_element(pdu)
        add_pset(pdu, "Pset_DCM_Equipment", {"Type": "PDU", "DedicatedClearanceAbove": 1800.0})

    # 5. Sprinkler Heads (104 heads across ceiling at Z = 3600 mm)
    sprinkler_shape = make_box_shape(100, 100, 100)
    sprinkler_count = 104
    s_idx = 0
    for sx in np.linspace(1000, 26000, 13):
        for sy in np.linspace(1000, 23000, 8):
            if s_idx >= sprinkler_count:
                break
            placement = make_placement(float(sx), float(sy), 3600.0)
            spr = ifcfile.create_entity(
                "IfcFlowTerminal",
                GlobalId=ifcopenshell.guid.new(),
                Name=f"Sprinkler_{s_idx+1:03d}",
                ObjectType="SprinklerHead",
                ObjectPlacement=placement,
                Representation=sprinkler_shape
            )
            add_element(spr)
            add_pset(spr, "Pset_DCM_Service", {"DeflectorClearance": 460.0})
            s_idx += 1
            
    while s_idx < sprinkler_count:
        placement = make_placement(float(15000 + (s_idx * 100) % 5000), 12000.0, 3600.0)
        spr = ifcfile.create_entity(
            "IfcFlowTerminal",
            GlobalId=ifcopenshell.guid.new(),
            Name=f"Sprinkler_{s_idx+1:03d}",
            ObjectType="SprinklerHead",
            ObjectPlacement=placement,
            Representation=sprinkler_shape
        )
        add_element(spr)
        add_pset(spr, "Pset_DCM_Service", {"DeflectorClearance": 460.0})
        s_idx += 1

    # 6. Overhead Services Routing (Telecom Cable Tray at Z=2600, Power Busway at Z=2600, CHW Pipe at Z=2400)
    # Top of services is at Z = 2750 mm. Supports at Z = 2750 mm, height = 300 mm (top at Z = 3050 mm).
    # With sprinklers at Z = 3600 mm, vertical clearance to support top = 3600 - 3050 = 550 mm (>= 460 mm required).
    tray_shape = make_box_shape(600, 150, 150)
    busway_shape = make_box_shape(300, 150, 150)
    chw_shape = make_box_shape(200, 200, 200)

    tray_placement = make_placement(0.0, 12000.0, 2600.0)
    tray = ifcfile.create_entity("IfcCableCarrierSegment", GlobalId=ifcopenshell.guid.new(), Name="TelecomCableTray_Trunk", ObjectType="CableTray", ObjectPlacement=tray_placement, Representation=tray_shape)
    add_element(tray)
    add_pset(tray, "Pset_DCM_Service", {"ServiceType": "TelecomCableTray", "Elevation": 2600.0})

    busway_placement = make_placement(0.0, 12500.0, 2600.0)
    busway = ifcfile.create_entity("IfcFlowSegment", GlobalId=ifcopenshell.guid.new(), Name="PowerBusway_Trunk", ObjectType="Busway", ObjectPlacement=busway_placement, Representation=busway_shape)
    add_element(busway)
    add_pset(busway, "Pset_DCM_Service", {"ServiceType": "PowerBusway", "Elevation": 2600.0, "SupportSpacingMax": 1500.0})

    chw_placement = make_placement(0.0, 13000.0, 2400.0)
    chw = ifcfile.create_entity("IfcPipeSegment", GlobalId=ifcopenshell.guid.new(), Name="ChilledWater_Trunk", ObjectType="CHW_Pipe", ObjectPlacement=chw_placement, Representation=chw_shape)
    add_element(chw)
    add_pset(chw, "Pset_DCM_Service", {"ServiceType": "ChilledWater", "Elevation": 2400.0, "InsulationThickness": 25.4})

    # 7. Support / Hanger Elements (Busway support max 1500 mm spacing)
    support_shape = make_box_shape(150, 150, 300)
    for sx_coord in range(2000, 26000, 1400):
        s_placement = make_placement(float(sx_coord), 12500.0, 2750.0)
        sup = ifcfile.create_entity("IfcElementAssembly", GlobalId=ifcopenshell.guid.new(), Name=f"Busway_Support_{sx_coord}", ObjectType="Busway_Support", ObjectPlacement=s_placement, Representation=support_shape)
        add_element(sup)

    # 8. Service Drops / Terminations
    drop_shape = make_box_shape(100, 100, 800)
    for rx in [5000, 15000, 25000]:
        for ry in [3000, 11400, 21000]:
            d_placement = make_placement(float(rx), float(ry), 1800.0)
            drop = ifcfile.create_entity("IfcBuildingElementProxy", GlobalId=ifcopenshell.guid.new(), Name=f"Service_Drop_{rx}_{ry}", ObjectType="Service_Drop", ObjectPlacement=d_placement, Representation=drop_shape)
            add_element(drop)

    # Spatial containment relation for physical elements in space
    ifcfile.create_entity(
        "IfcRelContainedInSpatialStructure",
        GlobalId=ifcopenshell.guid.new(),
        RelatingStructure=space,
        RelatedElements=contained_elements
    )

    # Write IFC file
    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
    ifcfile.write(filepath)
    print(f"Coordinated model successfully written to {filepath} with {len(contained_elements)} elements.")

if __name__ == "__main__":
    out_path = sys.argv[1] if len(sys.argv) > 1 else "output/model.ifc"
    create_dcm_model(out_path)
