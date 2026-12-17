# Read file
filename = 'input.txt'
# filename = 'sample_input.txt'
File.readlines(filename)

# Output solution to output.txt
File.open('output.txt', 'w') do |file|
  file.puts 'solution_1'
  file.puts 'solution_2'
end
