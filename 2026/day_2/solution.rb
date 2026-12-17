# Day 2: Fulminating Farmland
# The waypoints appear in a repeating pattern of six colors:
# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).

# filename = 'sample_input.txt'
filename = 'input.txt'

WAYPOINTS = 'roygbv'
program = File.read(filename).chomp

def calculate_next_waypoint(current_waypoint, target_waypoint)
  start = WAYPOINTS.index(current_waypoint)
  finish = WAYPOINTS.index(target_waypoint)

  return 6 if start == finish

  (finish - start) % WAYPOINTS.length
end

def calculate_total_distance(program)
  current_waypoint = 'r'
  total_distance = 0

  program.each_char do |target_waypoint|
    total_distance += calculate_next_waypoint(current_waypoint, target_waypoint)
    current_waypoint = target_waypoint
  end

  total_distance
end

def rearrange_program(program)
  # Create a Hash for counting occurences of waypoints
  counts = Hash.new(0)

  # Iterate the list of waypoints and increment the occurences
  program.each_char do |waypoint|
    counts[waypoint] += 1
  end

  rearranged_program = ''

  'rvbgyo'.each_char do |waypoint|
    repetitions = counts.fetch(waypoint, 0)
    rearranged_program << waypoint * repetitions
  end
  rearranged_program
end

new_program = rearrange_program(program)

# Output solution to output.txt
File.open('output.txt', 'w') do |file|
  file.puts calculate_total_distance(program)
  file.puts calculate_total_distance(new_program)
end
