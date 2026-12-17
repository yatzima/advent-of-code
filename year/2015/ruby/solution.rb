# Read file
filename = 'input.txt'
instructions = File.read(filename)

def find_floor_number(instructions)
  current_floor = 0
  instructions.each_char do |instruction|
    case instruction
    when '('
      current_floor += 1
    when ')'
      current_floor -= 1
    end
  end

  current_floor
end

def find_position_basement(instructions)
  current_floor = 0
  position = 0
  instructions.each_char do |instruction|
    case instruction
    when '('
      current_floor += 1
    when ')'
      current_floor -= 1
    end
    position += 1
    break if current_floor == -1
  end
  position
end

solution_1 = find_floor_number(instructions)
solution_2 = find_position_basement(instructions)

# Output solution to output.txt
File.open('output.txt', 'w') do |file|
  file.puts solution_1
  file.puts solution_2
end
