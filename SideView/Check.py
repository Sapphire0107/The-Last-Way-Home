import unreal as u, station
print("KEYS",[(i,k.export_text()) for i,k in station.buttons.items()])
u.get_editor_subsystem(u.LevelEditorSubsystem).load_level("/Game/Station")
w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
s=station.Stage(w)
print("CAPTION",s.caption.get_actor_rotation(),s.view.get_actor_rotation())
def run(n,*keys):
    for j in range(n):s.game.step(.05,set(keys))
    s.draw()
    print("TEST",s.game.stage,s.game.message,s.game.x)
run(38,"D")
run(1,"E")
run(122)
run(39,"F","D")
run(85)
run(50)
run(7,"D")
run(44,"SpaceBar")
assert s.game.stage==4
run(121,"D")
for i in range(3):run(1,"E");run(1)
run(110,"D")
assert s.game.stage==8
run(1,"R")
assert s.game.stage==0
print("PASS STATION")
print("MATCOUNT",u.MaterialEditingLibrary.get_num_material_expressions(u.load_asset("/Game/Palette/M_344448")))
station.tick(.016)
