import Fwd000
import Fwd001
import Fwd002
import Fwd003
import Fwd004
import Fwd005
import Fwd006
import Fwd007
import Fwd008
import Fwd009
import Fwd010
import Fwd011
import Fwd012
import Fwd013
import Fwd014
import Fwd015
import Fwd016
import Fwd017
import Fwd018
import Fwd019
import Fwd020
import Fwd021
import Fwd022
import Fwd023
import Fwd024
import Fwd025
import Fwd026
import Fwd027
import Fwd028
import Fwd029
import Fwd030
import Fwd031
import Fwd032
import Fwd033
import Fwd034
import Fwd035
import Fwd036
import Fwd037
import Fwd038
import Fwd039
import Fwd040
import Fwd041
import Fwd042
import Fwd043
import Fwd044
import Fwd045
import Fwd046
import Fwd047
import Fwd048
import Fwd049
import Fwd050
import Fwd051
import Fwd052
import Fwd053
import Fwd054
import Fwd055
import Fwd056
import Fwd057
import Fwd058
import Fwd059
import Fwd060
import Fwd061
import Fwd062
import Fwd063
import Fwd064
import Fwd065
import Fwd066
import Fwd067
import Fwd068
import Fwd069
import Fwd070
import Fwd071
import Fwd072
import Fwd073
import Fwd074
import Fwd075
import Fwd076
import Fwd077
import Fwd078
import Fwd079
import Fwd080
import Fwd081
import Fwd082
import Fwd083
import Fwd084
import Fwd085
import Fwd086
import Fwd087
import Fwd088
import Fwd089
import Fwd090
import Fwd091
import Fwd092
import Fwd093
import Fwd094
import Fwd095
import Fwd096
import Fwd097
import Fwd098
import Fwd099
import Fwd100
import Fwd101
import Fwd102
import Fwd103
import Fwd104
import Fwd105
import Fwd106
import Fwd107
import Fwd108
import Fwd109
import Fwd110
import Fwd111
import Fwd112
import Fwd113
import Fwd114
import Fwd115
import Fwd116
import Fwd117
import Fwd118
import Fwd119
import Fwd120
import Fwd121
import Fwd122
import Fwd123
import Fwd124
import Fwd125
import Fwd126
import Fwd127
import Fwd128
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry
theorem forward_all (p : Pose) (h : p ∈ pstar) : forwardCheck p = true := by
  simp only [pstar, List.mem_cons, List.not_mem_nil, or_false] at h
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact fwd_000
  · exact fwd_001
  · exact fwd_002
  · exact fwd_003
  · exact fwd_004
  · exact fwd_005
  · exact fwd_006
  · exact fwd_007
  · exact fwd_008
  · exact fwd_009
  · exact fwd_010
  · exact fwd_011
  · exact fwd_012
  · exact fwd_013
  · exact fwd_014
  · exact fwd_015
  · exact fwd_016
  · exact fwd_017
  · exact fwd_018
  · exact fwd_019
  · exact fwd_020
  · exact fwd_021
  · exact fwd_022
  · exact fwd_023
  · exact fwd_024
  · exact fwd_025
  · exact fwd_026
  · exact fwd_027
  · exact fwd_028
  · exact fwd_029
  · exact fwd_030
  · exact fwd_031
  · exact fwd_032
  · exact fwd_033
  · exact fwd_034
  · exact fwd_035
  · exact fwd_036
  · exact fwd_037
  · exact fwd_038
  · exact fwd_039
  · exact fwd_040
  · exact fwd_041
  · exact fwd_042
  · exact fwd_043
  · exact fwd_044
  · exact fwd_045
  · exact fwd_046
  · exact fwd_047
  · exact fwd_048
  · exact fwd_049
  · exact fwd_050
  · exact fwd_051
  · exact fwd_052
  · exact fwd_053
  · exact fwd_054
  · exact fwd_055
  · exact fwd_056
  · exact fwd_057
  · exact fwd_058
  · exact fwd_059
  · exact fwd_060
  · exact fwd_061
  · exact fwd_062
  · exact fwd_063
  · exact fwd_064
  · exact fwd_065
  · exact fwd_066
  · exact fwd_067
  · exact fwd_068
  · exact fwd_069
  · exact fwd_070
  · exact fwd_071
  · exact fwd_072
  · exact fwd_073
  · exact fwd_074
  · exact fwd_075
  · exact fwd_076
  · exact fwd_077
  · exact fwd_078
  · exact fwd_079
  · exact fwd_080
  · exact fwd_081
  · exact fwd_082
  · exact fwd_083
  · exact fwd_084
  · exact fwd_085
  · exact fwd_086
  · exact fwd_087
  · exact fwd_088
  · exact fwd_089
  · exact fwd_090
  · exact fwd_091
  · exact fwd_092
  · exact fwd_093
  · exact fwd_094
  · exact fwd_095
  · exact fwd_096
  · exact fwd_097
  · exact fwd_098
  · exact fwd_099
  · exact fwd_100
  · exact fwd_101
  · exact fwd_102
  · exact fwd_103
  · exact fwd_104
  · exact fwd_105
  · exact fwd_106
  · exact fwd_107
  · exact fwd_108
  · exact fwd_109
  · exact fwd_110
  · exact fwd_111
  · exact fwd_112
  · exact fwd_113
  · exact fwd_114
  · exact fwd_115
  · exact fwd_116
  · exact fwd_117
  · exact fwd_118
  · exact fwd_119
  · exact fwd_120
  · exact fwd_121
  · exact fwd_122
  · exact fwd_123
  · exact fwd_124
  · exact fwd_125
  · exact fwd_126
  · exact fwd_127
  · exact fwd_128
#print axioms forward_all
end F129.Geometry
