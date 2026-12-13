import unreal as u,json,os
V=u.Vector
root=u.Paths.convert_relative_path_to_full(u.Paths.project_dir())
level=u.get_editor_subsystem(u.LevelEditorSubsystem)
actors=u.get_editor_subsystem(u.EditorActorSubsystem)
tools=u.AssetToolsHelpers.get_asset_tools()
lib=u.MaterialEditingLibrary
assets=u.EditorAssetLibrary
print("KEYCHECK",u.Key().import_text("A"),u.HorizTextAligment.EHTA_CENTER,u.EditorLevelLibrary.get_pie_worlds.__doc__)
assert level.new_level("/Game/Station"), "Station already exists. This builder is for an empty Content folder."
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
        for factor,prop in [(1,u.MaterialProperty.MP_BASE_COLOR),(.68 if c in ("c8fff0","ff4837","ffc347","82afb0") else .065,u.MaterialProperty.MP_EMISSIVE_COLOR)]:
            n=lib.create_material_expression(m,u.MaterialExpressionConstant3Vector,-320,int(factor*240))
            n.set_editor_property("constant",u.LinearColor(*[v*factor for v in rgb],1))
            lib.connect_material_property(n,"",prop)

        assets.save_loaded_asset(m)
    mats[c]=m
    return m
def spawn(cls,tag,x,y,z,rot=u.Rotator()):
    a=actors.spawn_actor_from_class(cls,V(-z,x,-y),rot)
    a.set_editor_property("tags",[tag])
    a.set_actor_label(tag)
    return a
def mobile(a):a.root_component.set_mobility(u.ComponentMobility.MOVABLE)
cam=spawn(u.CameraActor,"view",320,180,1000)
mobile(cam)
cam.camera_component.set_field_of_view(35.49)
cam.camera_component.set_constraint_aspect_ratio(True)
spawn(u.PlayerStart,"start",120,100,400)
for tag,x,y,w,h,c,z,d in json.load(open(os.path.join(root,"Scene.json"))):
    if w<5 and z==-92:continue
    who=tag in ("boy","zhou","cop")
    if who:
        x+=dict(boy=1650,zhou=118,cop=865)[tag]
        y+=284
    a=spawn(u.StaticMeshActor,tag,x+w/2,y+h/2,z)
    if who:mobile(a)
    mesh=a.static_mesh_component
    mesh.set_static_mesh(cube)
    mesh.set_material(0,mat(c))
    mesh.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    a.set_actor_scale3d(V(d/100,w/100,h/100))
    if tag in ("boy","cop"):a.set_actor_hidden_in_game(True)
for x in range(28,2250,280):
    a=spawn(u.PointLight,"lamp",x,65,75)
    mobile(a)
    l=a.light_component
    l.set_cast_shadows(False)
    l.set_intensity(650)
    l.set_light_color(u.LinearColor(.53,.9,1,1))
    l.set_attenuation_radius(345)
a=spawn(u.PointLight,"beam",178,210,76)
mobile(a)
a.light_component.set_cast_shadows(False)
a.light_component.set_intensity(0)
a.light_component.set_attenuation_radius(265)
a.light_component.set_light_color(u.LinearColor(1,.83,.58,1))
title=spawn(u.TextRenderActor,"caption",320,314,92,u.Rotator(0,0,180))
mobile(title)
t=title.get_component_by_class(u.TextRenderComponent)
t.set_horizontal_alignment(u.HorizTextAligment.EHTA_CENTER)
t.set_world_size(14)
t.set_text("MIST    /    01     +     A D   Move     E   Answer")

assert level.save_current_level()
print("STATION READY")



