# Read file
filename = 'input.txt'
dimensions = File.readlines(filename)

def parse(dimension)
  dimension.split('x').map(&:to_i)
end

def surface_area(dimension)
  l, w, h = parse(dimension)
  sides = [(l * w), (w * h), (h * l)]
  2 * sides.sum + sides.min
end

def ribbon_length(dimension)
  dimension = parse(dimension)
  length_to_wrap = dimension
                   .min(2)
                   .map { |n| n * 2 }
                   .sum
  length_for_bow = dimension.inject(:*)
  length_to_wrap + length_for_bow
end

solution_1 = dimensions.sum { |dimension| surface_area(dimension) }
solution_2 = dimensions.sum { |dimension| ribbon_length(dimension) }

# Output solution to output.txt
File.open('output.txt', 'w') do |file|
  file.puts solution_1
  file.puts solution_2
end
