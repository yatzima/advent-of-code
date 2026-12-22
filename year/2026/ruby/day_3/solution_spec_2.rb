require_relative 'solution'

test_cases = []
squares = [1, 6, 5, 196]

squares.each do |expected_squares|
  filename = "sample_inputs/rotational_square_#{expected_squares}sq.txt"
  input = File.readlines(filename, chomp: true)
  current_map = []

  input.each do |row|
    if row.empty?
      unless current_map.empty?
        test_cases << [expected_squares, current_map]
        current_map = []
      end
    else
      current_map << row
    end
  end

  test_cases << [expected_squares, current_map] unless current_map.empty?
end

RSpec.describe '#calculate_squares_for_map' do
  test_cases.each do |expected_squares, map|
    it "returns #{expected_squares} for the map" do
      expect(calculate_squares_for_map(map).sum).to eq(expected_squares)
    end
  end
end
