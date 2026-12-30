# Tui-Navigation
Just a simple python program what is TUI navigation



Usage is pretty simple
                      This is the names for your well "apps".  These are the functions what the Tui navigation will run when run it. this is just for the decorations (not required) first one is the arrow
                                                                                                                                      2nd one is the unselected 3rd one is selected
Example = TuiNavigation.Tuiprogram(["example1","example2","example3"],[example1_func,example2_func,example3_func],"bold green", "bold white", "bold blue") 

#and finnaly to run it you use 
Example.navigation()

to exit you can make a func what returns True so

def exit():
  return True
