import sys

def main():
  if len(sys.argv) < 2:
    return

  try:
      shift = int(sys.argv[1])
  except ValueError:
      return

  for line in sys.stdin:
    line = line.upper()
    
    encoded_chars = []
    
    for char in line:
      if 'A' <= char <= 'Z':
          shifted_char = chr(((ord(char) - ord('A') + shift) % 26) + ord('A'))
          encoded_chars.append(shifted_char)
    
    output = ""
    for i, char in enumerate(encoded_chars):
      output += char
      
      if (i + 1) % 5 == 0:
          if (i + 1) % 50 == 0:
              output += "\n"
          else:
              output += " "
  
    if output:
      print(output.strip())

if __name__ == "__main__":
  main()