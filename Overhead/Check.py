import unreal as u, station
u.get_editor_subsystem(u.LevelEditorSubsystem).load_level("/Game/Overhead")
w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
s=station.Stage(w)
def run(n,*keys):
    for j in range(n):s.game.step(.05,set(keys))
    s.draw()
    print("ROOM",s.game.stage,s.game.x,s.game.y,s.game.message)
run(22,"D");run(8,"W");run(1,"E");run(112);run(12,"S","F");run(32,"D");run(13,"S");run(20,"D")
assert s.game.stage==3
run(115);assert s.game.stage==9
run(45);run(44,"SpaceBar")
assert s.game.stage==4
run(9,"W");run(59,"D");run(20,"W")
for i in range(3):run(1,"E");run(1)
assert s.game.stage==7
run(7,"S");run(110,"D")
assert s.game.stage==8
run(1,"R")
assert s.game.stage==0
print("PASSED")



