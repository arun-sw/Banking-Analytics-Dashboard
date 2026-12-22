let
    RegionList = {"North", "South", "East", "West"},
    SegmentList = {"Retail", "Premium", "Business"},
    Records = List.Transform({1..3000}, (i) =>
        let
            mix = (a, b, m) => Number.Mod(i*a+b,m),
            income = 30000 + mix(719,13,170000),
            loan = Number.RoundDown(income*(20+mix(139,17,180))/100),
            deposit = Number.RoundDown(income*(15+mix(113,31,115))/100)
        in
            {"DEMO-" & Text.PadStart(Text.From(i),4,"0"), RegionList{mix(73,11,4)}, SegmentList{mix(29,17,3)}, 18+mix(37,3,63), 2017+mix(43,2,10), income, loan, deposit, 500+mix(283,19,11500), 1+mix(17,7,5)}),
    Rows = #table({"Customer ID", "Region", "Segment", "Age", "Year Joined", "Income", "Loan Balance", "Deposit Balance", "Credit Balance", "Risk Score"}, Records),
    Typed = Table.TransformColumnTypes(Rows, {{"Customer ID", type text}, {"Region", type text}, {"Segment", type text}, {"Age", Int64.Type}, {"Year Joined", Int64.Type}, {"Income", Int64.Type}, {"Loan Balance", Int64.Type}, {"Deposit Balance", Int64.Type}, {"Credit Balance", Int64.Type}, {"Risk Score", Int64.Type}})
in
    Typed
