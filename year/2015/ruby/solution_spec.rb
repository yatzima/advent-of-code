require_relative 'solution'

cases_1 = [
  ['sample input 0', '(())', 0],
  ['sample input 1', '()()', 0],
  ['sample input 2', '(((', 3],
  ['sample input 3', '(()(()(', 3],
  ['sample input 4', '))(((((', 3],
  ['sample input 5', '())', -1],
  ['sample input 6', '))(', -1],
  ['sample input 7', ')))', -3],
  ['sample input 8', ')())())', -3]
]

cases_2 = [
  ['sample input 0', ')', 1],
  ['sample input 1', '()())', 5]
]

RSpec.describe '#calculate_which_floor' do
  cases_1.each do |description, input, expected|
    it "returns the floor number for #{description}" do
      expect(find_floor_number(input)).to eq(expected)
    end
  end
end

RSpec.describe '#find_position_for_basement' do
  cases_2.each do |description, input, expected|
    it "returns the position for #{description}" do
      expect(find_position_basement(input)).to eq(expected)
    end
  end
end
