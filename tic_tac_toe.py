from random import randrange
board=[["1","2","3"],["4","X","6"],["7","8","9"]]
def display_board(board):
    for i in range(len(board)):
          fila=board[i]
          print(fila[0], "|", fila[1], "|", fila[2])
          if i<2:
                print("----------")

def enter_move(board):
      while True:
          numero=int(input("Introduce el numero de casilla donde deseas introducir tu ficha:"))
          fila=(numero-1)//3
          columna=(numero-1)%3
          if board[fila][columna]==str(numero):
               break
          else:
               print("Esta casilla esta ocupada, introduce otra.")
      board[fila][columna]="O"

def make_list_of_free_fields(board):
      free=[]
      for i in range(len(board)):
           for k in range(len(board[i])):
                if board[i][k] not in ["X", "O"]:
                     free.append((i,k))
      return free
                
def victory_for(board, sign):
      if board[0][0]==sign and board[0][1]==sign and board[0][2]==sign:
            return True
      elif board[1][0]==sign and board[1][1]==sign and board[1][2]==sign:
            return True
      elif board[2][0]==sign and board[2][1]==sign and board[2][2]==sign:  
            return True
      elif board[0][0]==sign and board[1][0]==sign and board[2][0]==sign:
            return True
      elif board[0][1]==sign and board[1][1]==sign and board[2][1]==sign:
            return True
      elif board[0][2]==sign and board[1][2]==sign and board[2][2]==sign:
            return True
      elif board[0][0]==sign and board[1][1]==sign and board[2][2]==sign:
            return True
      elif board[0][2]==sign and board[1][1]==sign and board[2][0]==sign:
            return True
      else: return False

def draw_move(board):
      libres = make_list_of_free_fields(board)
      indice = randrange(len(libres))
      tupla=libres[indice]
      fila, columna=tupla
      board[fila][columna]="X"

board = [["1","2","3"], ["4","5","6"], ["7","8","9"]]
board[1][1] = "X"
while not victory_for(board,"O") and not victory_for(board,"X") and len(make_list_of_free_fields(board))>0:
      display_board(board)
      enter_move(board)
      display_board(board)
      if victory_for(board, "O"):
            print("¡Ha ganado el jugador!")
            break
      if len(make_list_of_free_fields(board))==0:
            print("Empate.")
            break
      print()
      print("Turno de la maquina:")
      display_board(board)
      draw_move(board)
      if victory_for(board, "X"):
            print("¡Ha ganado la maquina!")
            break
      if len(make_list_of_free_fields(board))==0:
                  print("Empate.")
                  break
      print()