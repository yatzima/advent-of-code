require_relative 'solution'

cases = [
  ['sample input 0', 'rybryb', 'rrbbyy', 32],
  ['sample input 1', 'vrvbvg', 'rvvvbg', 33]
]
RSpec.describe '#rearrange_program' do
  cases.each do |description, input, expected_program, expected_distance|
    it "returns the expected rearranged program for #{description}" do
      rearranged_program = rearrange_program(input)
      expect(rearranged_program).to eq(expected_program)
      expect(calculate_total_distance(rearranged_program)).to eq(expected_distance)
    end
  end
end

cases = [
  ['sample input 0', 'groovyyoyo', 55],
  ['sample input 1', 'roygbvroygbvroygbv', 103]
]
RSpec.describe '#calculate_new_total_distance' do
  cases.each do |description, input, expected|
    it "returns the expected total for #{description}" do
      rearranged_program = rearrange_program(input)
      expect(calculate_total_distance(rearranged_program)).to eq(expected)
    end
  end
end
