require_relative 'solution'

cases = [
  ['sample input 0', '(())', 0]
]

RSpec.describe '#test_solution' do
  cases.each do |description, input, expected|
    it "test solution for #{description}" do
      expect(function(input)).to eq(expected)
    end
  end
end
