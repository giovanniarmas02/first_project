import time
from random import randrange

board=[["1","2","3"],["4","X","6"],["7","8","9"]]
def display_board(board):
    for i in range(len(board)):
          row=board[i]
          print(row[0], "|", row[1], "|", row[2])
          if i<2:
                print("----------")

def enter_move(board):
      while True:
          num=int(input("Enter the number of box where you want to place your token:"))
          row=(num-1)//3
          column=(num-1)%3
          if board[row][column]==str(num):
               break
          else:
               print("This box is filled, please enter other.")
      board[row][column]="O"

def make_list_of_free_fields(board):
      free=[]
      for i in range(len(board)):
           for k in range(len(board[i])):
                if board[i][k] not in ["X", "O"]:
                     free.append((i,k))
      return free
                
def victory_for(board, sign):
      if (
            (board[0][0]==sign and board[0][1]==sign and board[0][2]==sign)
            or (board[1][0]==sign and board[1][1]==sign and board[1][2]==sign)
            or (board[2][0]==sign and board[2][1]==sign and board[2][2]==sign) 
            or (board[0][0]==sign and board[1][0]==sign and board[2][0]==sign)
            or (board[0][1]==sign and board[1][1]==sign and board[2][1]==sign)   
            or (board[0][2]==sign and board[1][2]==sign and board[2][2]==sign)
            or (board[0][0]==sign and board[1][1]==sign and board[2][2]==sign)
            or (board[0][2]==sign and board[1][1]==sign and board[2][0]==sign)
      ):
            return True


def draw_move(board):
      free = make_list_of_free_fields(board)
      index = randrange(len(free))
      tupla=free[index]
      row, column=tupla
      board[row][column]="X"

board = [["1","2","3"], ["4","5","6"], ["7","8","9"]]
board[1][1] = "X"
while not victory_for(board,"O") and not victory_for(board,"X") and len(make_list_of_free_fields(board))>0:
      display_board(board)
      enter_move(board)
      display_board(board)
      time.sleep(1)
      if victory_for(board, "O"):
            print("The user won!")
            break
      if len(make_list_of_free_fields(board))==0:
            print("Draw.")
            break
      print()
      print("Machine turn:")
      time.sleep(1)
      display_board(board)
      draw_move(board)
      print("The machine made his move.")
      if victory_for(board, "X"):
            print("The machine won!")
            break
      if len(make_list_of_free_fields(board))==0:
                  print("Draw.")
                  break
      print()
      time.sleep(1)