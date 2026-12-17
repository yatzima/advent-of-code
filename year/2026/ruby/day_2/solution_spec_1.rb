require_relative 'solution'

cases = [
  ['sample input 0', 'obbvb', 16],
  ['sample input 1', 'roygbv', 11],
  ['sample input 2', 'vbgyor', 30],
  ['sample input 3', 'vvvvvv', 35]
]

RSpec.describe '#calculate_total_distance' do
  cases.each do |description, input, expected|
    it "returns the expected total for #{description}" do
      expect(calculate_total_distance(input)).to eq(expected)
    end
  end
end
