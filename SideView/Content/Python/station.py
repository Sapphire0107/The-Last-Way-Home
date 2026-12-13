import unreal as u
from story import Story
V=u.Vector
def key(name):
    k=u.Key()
    k.import_text(name)
    return k
buttons={i:key(i) for i in ("A","D","F","E","R","SpaceBar")}
class Stage:
    def __init__(self,world):
        self.world=world
        self.game=Story()
        self.groups={}
        self.last=None
        for label in ("zhou","boy","cop","view","caption","lamp","beam","photo","led"):
            self.groups[label]=list(u.GameplayStatics.get_all_actors_with_tag(world,label))
            assert self.groups[label],label
        self.view=self.groups["view"][0]
        self.caption=self.groups["caption"][0]
        self.txt=self.caption.get_component_by_class(u.TextRenderComponent)
        self.beam=self.groups["beam"][0]
        self.offsets={}
        for label,base in (("zhou",118),("cop",865),("boy",1650)):
            for a in self.groups[label]:
                self.offsets[a]=a.get_actor_location()-V(0,base,0)
    def move(self,label,x,h,face,visible):
        for a in self.groups[label]:
            if self.changed:a.set_actor_hidden_in_game(not visible)
            if visible:
                p=self.offsets[a]
                a.set_actor_location(V(p.x,x+face*p.y,p.z+h),False,True)
    def draw(self):
        g=self.game
        self.changed=self.last!=g.stage
        self.last=g.stage
        center=min(1840,max(320,g.x+85))
        self.view.set_actor_location(V(-1000,center,-180),False,True)
        self.caption.set_actor_location(V(-92,center,-311),False,True)
        self.txt.set_text(g.message)
        self.move("zhou",g.x,g.bob,g.face,True)
        self.move("boy",g.boy,0,-1,g.stage==7)
        self.move("cop",g.enemy,0,-1,g.stage in (3,9))
        self.beam.set_actor_location(V(-76,g.x+g.face*108,-217),False,True)
        self.beam.light_component.set_intensity((1700 if "SpaceBar" in g.old else 620) if g.light else 0)
        if self.changed:
            for a in self.groups["lamp"]:a.light_component.set_intensity(650 if g.stage<2 else 48)
            self.groups["photo"][0].set_actor_hidden_in_game(g.stage>=5 and g.stage!=9)
            self.groups["led"][0].set_actor_hidden_in_game(g.stage!=0)

active=None
def tick(dt):
    global active
    world=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_game_world()
    if not world:
        active=None
        return

    if "Station" not in world.get_name():return
    pc=u.GameplayStatics.get_player_controller(world,0)
    if not pc:return
    if active is None or active.world!=world:
        active=Stage(world)
        pc.set_ignore_move_input(True)
        pc.set_ignore_look_input(True)
        pawn=pc.get_controlled_pawn()
        if pawn:pawn.set_actor_hidden_in_game(True)
    if pc.get_view_target()!=active.view:pc.set_view_target_with_blend(active.view,0.)
    active.game.step(min(.05,dt),{i for i,k in buttons.items() if pc.is_input_key_down(k)})
    active.draw()

