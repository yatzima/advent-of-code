require_relative 'solution'

cases_1 = [
  ['2x3x4', 58],
  ['1x1x10', 43]
]
cases_2 = [
  ['2x3x4', 34],
  ['1x1x10', 14]
]

RSpec.describe '#calculate_wrapping_paper' do
  cases_1.each do |input, expected|
    it 'test solution' do
      expect(surface_area(input)).to eq(expected)
    end
  end
end

RSpec.describe '#calculate_ribbon_length' do
  cases_2.each do |input, expected|
    it 'test solution' do
      expect(ribbon_length(input)).to eq(expected)
    end
  end
end
