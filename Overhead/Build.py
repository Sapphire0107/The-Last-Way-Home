import unreal as u,json,os
V=u.Vector
root=u.Paths.convert_relative_path_to_full(u.Paths.project_dir())
level=u.get_editor_subsystem(u.LevelEditorSubsystem)
actors=u.get_editor_subsystem(u.EditorActorSubsystem)
tools=u.AssetToolsHelpers.get_asset_tools()
lib=u.MaterialEditingLibrary
assets=u.EditorAssetLibrary
print("KEYCHECK",u.Key().import_text("A"),u.HorizTextAligment.EHTA_CENTER,u.EditorLevelLibrary.get_pie_worlds.__doc__)
assert level.new_level("/Game/Overhead"), "Station already exists. This builder is for an empty Content folder."
cube=u.load_asset("/Engine/BasicShapes/Cube")
mats={}
def mat(c):
    if c in mats:return mats[c]
    name="M_"+c
    path="/Game/Palette/"+name
    if assets.does_asset_exist(path):m=assets.load_asset(path)
    else:
        m=tools.create_asset(name,"/Game/Palette",u.Material,u.MaterialFactoryNew())
        rgb=[(int(c[i:i+2],16)/255)**2.2 for i in (0,2,4)]
        for factor,prop in [(1,u.MaterialProperty.MP_BASE_COLOR),(.68 if c in ("c8fff0","ff4837","ffc347","82afb0") else .15,u.MaterialProperty.MP_EMISSIVE_COLOR)]:
            n=lib.create_material_expression(m,u.MaterialExpressionConstant3Vector,-320,int(factor*240))
            n.set_editor_property("constant",u.LinearColor(*[v*factor for v in rgb],1))
            lib.connect_material_property(n,"",prop)

        assets.save_loaded_asset(m)
    mats[c]=m
    return m
def spawn(cls,tag,x,y,z,rot=u.Rotator()):
    a=actors.spawn_actor_from_class(cls,V(-y,x,z),rot)
    a.set_editor_property("tags",[tag])
    a.set_actor_label(tag)
    return a
def mobile(a):a.root_component.set_mobility(u.ComponentMobility.MOVABLE)
cam=spawn(u.CameraActor,"view",400,1733,1485,u.Rotator(0,-45,0))
mobile(cam)
cam.camera_component.set_field_of_view(25.75)
cam.camera_component.set_constraint_aspect_ratio(True)
spawn(u.PlayerStart,"start",220,250,350)
with open(os.path.join(root,"layout.json")) as file: layout=json.load(file)
for x,y,z,w,d,h,c,tag in layout["scene"]:
    a=spawn(u.StaticMeshActor,tag,x+w/2,y+d/2,z+h/2)
    if tag in ("zhou","cop","boy"):mobile(a)
    m=a.static_mesh_component
    m.set_static_mesh(cube)
    m.set_material(0,mat(c))
    m.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    a.set_actor_scale3d(V(d/100,w/100,h/100))
    if tag in ("boy","cop"):a.set_actor_hidden_in_game(True)
for x,y in [(150,100),(572,96),(390,400),(858,90),(1250,120),(980,438),(1600,125),(2020,120),(1840,410),(300,250)]:
    beam=x==300
    a=spawn(u.PointLight,"beam" if beam else "lamp",x,y,105 if beam else 180)
    mobile(a)
    l=a.light_component
    l.set_cast_shadows(False)
    l.set_intensity(0 if beam else 1650)
    l.set_attenuation_radius(320 if beam else 478)
    l.set_light_color(u.LinearColor(1,.72,.36,1) if beam or y>380 else u.LinearColor(.44,.85,1,1))
title=spawn(u.TextRenderActor,"caption",400,951,569,u.Rotator(0,45,180))
mobile(title)
t=title.get_component_by_class(u.TextRenderComponent)
t.set_horizontal_alignment(u.HorizTextAligment.EHTA_CENTER)
t.set_world_size(7)
t.set_text("W A S D   /   Find the phone")
assert level.save_current_level()
print("OVERHEAD READY")
