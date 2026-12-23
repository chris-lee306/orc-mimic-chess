import chess, chess.engine
board = chess.Board()
engine = chess.engine.SimpleEngine.popen_uci(r"C:\dev\stockfish\stockfish.exe")
for _ in range(3):
    move = engine.play(board, chess.engine.Limit(time=0.1)).move
    print(move)
    board.push(move)
engine.quit()
