# Read file
filename = 'input.txt'
# filename = 'sample_input.txt'
ids = File.readlines(filename, chomp: true).map { |id| Integer(id) }

# Create a Hash for counting occurences
counts = Hash.new(0)

# Iterate the list of IDs and increment the occurences
ids.each do |id|
  counts[id] += 1
end

# Sort the hash on occurences
sorted_inc = counts.sort_by { |id, count| -count }.to_h
sorted_dec = counts.sort_by { |id, count| count }.to_h

top_three_ids = sorted_inc.first(3).map { |id, _count| id }
bottom_three_ids = sorted_dec.first(3).map { |id, _count| id }

# Multiply by reduce
product_1 = top_three_ids.reduce(1, :*)
product_2 = bottom_three_ids.reduce(1, :*)

# Output solution to output.txt
File.open('output.txt', 'w') do |file|
  file.puts product_1
  file.puts product_2
end
