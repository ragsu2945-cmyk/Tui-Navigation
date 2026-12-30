import readchar
from os import system
from rich import print

class Tuiprogram:

    def __init__(self,option,logic = None,arrow_color = "bold green" ,unselect_option_color = "bold white" ,selected_option_color = "bold white" ):
        self.logic = logic if logic is not None else [self.notdone] * len(option)
        self.option = option
        self.arrow_color = arrow_color
        self.selected_option_color = selected_option_color
        self.unselect_option_color = unselect_option_color
        self.nav = 0
        self.moves = 0
        
    def draw(self):
        lines = []
    
        for i, options in enumerate(self.option):
            if i == self.nav:
                lines.append(Text.from_markup(
                    f"[{self.arrow_color}]==>[/] "
                    f"[{self.selected_option_color}]{options}"
                ))
            else:
                lines.append(Text.from_markup(
                    f"    [{self.unselect_option_color}]{options}"
                ))
    
        return Group(*lines)
    def notdone(self):
        pass
    def navigation(self):
        with Live(self.draw(), console=console, screen=False) as live:
            while True:
                key = readchar.readkey()
    
                if key == readchar.key.DOWN:
                    self.nav += 1
                    self.moves += 1
    
                elif key == readchar.key.UP:
                    self.nav -= 1
                    self.moves += 1
    
                elif key == readchar.key.ENTER:
                    if self.btn_logic():
                        break
    
                if self.nav >= len(self.option) or self.nav < 0:
                    self.nav = 0

            live.update(self.draw())
    def btn_logic(self):
        #old dinosaur poop
        #if self.nav == 0:
        #    print(f"you have moved: {self.moves}")
        #elif self.nav == 3:
        #    print("bye bye")
        #   return True
        
        #this new technolay
        #tbh i bearly know what this dose
        return self.logic[self.nav]()
        
        
               
# these are the tests of the program so thats why they are here               
#def hola():
#    print("hola how ya doin")
#def boom_boom_exit():
#    return True
#def movings():
#    total_move = test.moves
#    print(f"you have moved {total_move}")
#test = Tuiprogram(["hello","moves","example3","exit"])
#test.draw()
#test.navigation()
        
 #[hola,movings,notdone,boom_boom_exit]       
        

