# Day 3:
SEEN_SQUARES = Hash.new(false)

def create_lookup_array(map)
  # Create Lookup array with default false value
  height = map.size
  width = map[0].size
  lookup_array = Array.new(height) { Array.new(width, false) }
  tree_locations = []

  # Iterate through the map and populate bool matrix
  map.each_with_index do |line, row|
    line.each_char.with_index do |char, col|
      if char == '#'
        lookup_array[row][col] = true
        tree_locations << [row, col]
      end
    end
  end
  [lookup_array, tree_locations, height, width]
end

def get_diff(tree_1, tree_2)
  diff_row = (tree_2[0] - tree_1[0])
  diff_col = (tree_2[1] - tree_1[1])
  [diff_row, diff_col]
end

def square?(lookup_array, tree_location, square_width, height, width)
  row, col = tree_location
  # return false if row + square_width >= width ||
  #                 col + square_width >= height
  return false if row + square_width >= height || col + square_width >= width

  top_left = lookup_array[row][col]
  top_right = lookup_array[row + square_width][col]
  bottom_left = lookup_array[row][col + square_width]
  bottom_right = lookup_array[row + square_width][col + square_width]
  top_left && top_right && bottom_left && bottom_right
end

def rotational_square?(lookup_array, tree_location, diff, height, width)
  row, col = tree_location
  delta_row = diff[0]
  delta_col = diff[1]
  return false if row + delta_col.abs >= height ||
                  row + delta_row + delta_col.abs >= height ||
                  col + delta_row.abs >= width ||
                  col + delta_col + delta_row >= width ||
                  if delta_col.negative?
                    return false if (col - delta_col.abs).negative?
                  elsif (col - delta_row.abs).negative?
                    return false
                  end

  first_pos = [row, col]
  second_pos = [row + delta_row, col + delta_col]
  third_pos = if delta_col.negative?
                [row + delta_col.abs,
                 col + delta_row.abs]
              else
                [row + delta_col.abs, col - delta_row.abs]
              end
  last_pos = if delta_col.negative?
               [row + delta_row + delta_col.abs,
                col + delta_col + delta_row]
             else
               [row + delta_row + delta_col.abs,
                col + delta_col - delta_row]
             end

  first = lookup_array[row][col]
  second = lookup_array[row + delta_row][col + delta_col]
  third = delta_col.negative? ? lookup_array[row + delta_col.abs][col + delta_row.abs] : lookup_array[row + delta_col.abs][col - delta_row.abs]
  last = delta_col.negative? ? lookup_array[row + delta_row + delta_col.abs][col + delta_col + delta_row] : lookup_array[row + delta_row + delta_col.abs][col + delta_col - delta_row]

  key = [first_pos, second_pos, third_pos, last_pos].sort

  return false if SEEN_SQUARES[key]

  SEEN_SQUARES[key] = true
  first && second && third && last
end

def calculate_squares_for_map(map)
  SEEN_SQUARES.clear
  lookup_array, tree_locations, height, width = create_lookup_array(map)

  # Iterate through tree_locations
  number_of_valid_squares = 0
  number_of_valid_rotational_squares = 0
  tree_locations[0..-2].each_with_index do |tree_1, i|
    tree_locations[i + 1..-1].each do |tree_2|
      diff = get_diff(tree_1, tree_2)
      # If same row
      if tree_1[0] == tree_2[0]
        # take the diff in col
        square_width = diff[1]
        number_of_valid_squares += 1 if square?(lookup_array, tree_1, square_width, height, width)
      # if same col but not same row skip
      elsif tree_1[1] == tree_2[1] && tree_1[0] != tree_2[0]
        next
      elsif rotational_square?(lookup_array, tree_1, diff, height, width)
        number_of_valid_rotational_squares += 1
      end
    end
  end
  [number_of_valid_squares, number_of_valid_rotational_squares]
end

def main
  map = File.readlines('input.txt', chomp: true)
  squares, rotational = calculate_squares_for_map(map)

  # Output solution to output.txt
  File.open('output.txt', 'w') do |file|
    file.puts squares
    file.puts squares + rotational
  end
end

main if __FILE__ == $PROGRAM_NAME
