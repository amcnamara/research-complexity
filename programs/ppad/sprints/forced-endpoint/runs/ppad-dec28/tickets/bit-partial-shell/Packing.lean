import Std

/- The concrete rows below are numbered by bit or site, starting at zero.
   views.py checks the link with the geometric enumeration. -/
namespace ShellPack

abbrev Rows := List (List Nat)

def meets (rs : Rows) (s : List Nat) : Prop :=
  ∀ r ∈ rs, ∃ i ∈ r, i ∈ s

def disj (r t : List Nat) := ∀ i ∈ r, i ∉ t

theorem packing {rs : Rows} {s : List Nat} (p : rs.Pairwise disj)
    (h : meets rs s) : rs.length ≤ s.length := by
  induction rs generalizing s with
  | nil => simp
  | cons r rs ih =>
    obtain ⟨i, hi, hs⟩ := h r (by simp)
    obtain ⟨hd, hp⟩ := List.pairwise_cons.mp p
    have h' : meets rs (s.erase i) := by
      intro t ht
      obtain ⟨j, hj, hjs⟩ := h t (by simp [ht])
      have ne : j ≠ i := by
        intro eq
        apply hd t ht i hi
        exact eq ▸ hj
      exact ⟨j, hj, (List.mem_erase_of_ne ne).mpr hjs⟩
    have bound := ih hp h'
    rw [List.length_erase_of_mem hs] at bound
    have pos := List.length_pos_of_mem hs
    simp only [List.length_cons]
    omega

def separate : Rows → Bool
  | [] => true
  | r :: rs => (rs.all fun t => r.all fun i => !(t.contains i)) && separate rs

theorem separate_ok {rs : Rows} (h : separate rs = true) : rs.Pairwise disj := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    simp only [separate, Bool.and_eq_true, List.all_eq_true, Bool.not_eq_true'] at h
    refine List.pairwise_cons.mpr ⟨?_, ih h.2⟩
    intro t ht i hi hi'
    have yes := List.contains_iff_mem.mpr hi'
    rw [h.1 t ht i hi] at yes
    contradiction

def check (rs pack : Rows) (s : List Nat) (n : Nat) : Bool :=
  separate pack && (pack.all fun r => rs.contains r) &&
  (rs.all fun r => r.any fun i => s.contains i) &&
  (pack.length == n) && (s.length == n)

def optimal (rs : Rows) (s : List Nat) (n : Nat) : Prop :=
  meets rs s ∧ s.length = n ∧ ∀ u, meets rs u → n ≤ u.length

theorem sound {rs pack : Rows} {s : List Nat} {n : Nat}
    (h : check rs pack s n = true) : optimal rs s n := by
  simp only [check, Bool.and_eq_true, List.all_eq_true, List.any_eq_true,
    List.contains_iff_mem, beq_iff_eq] at h
  obtain ⟨⟨⟨⟨hd, hs⟩, hm⟩, hp⟩, hn⟩ := h
  refine ⟨hm, hn, ?_⟩
  intro u hu
  rw [← hp]
  exact packing (separate_ok hd) (fun r hr => hu r (hs r hr))

set_option maxRecDepth 10000
set_option maxHeartbeats 3000000
#print axioms sound

-- Finite certificates

def bits2Rows : Rows := [
  [9, 10],
  [11, 12],
  [20, 23],
  [22, 25],
  [10, 12, 13],
  [13, 14, 16],
  [16, 18, 21],
  [20, 21, 22],
  [6, 9, 11, 13, 15],
  [19, 21, 23, 25, 26],
  [1, 3, 5, 7, 30],
  [1, 2, 27, 29, 31]]
def bits2Pack : Rows := [
  [9, 10],
  [11, 12],
  [20, 23],
  [22, 25],
  [13, 14, 16],
  [1, 3, 5, 7, 30]]
def bits2Set : List Nat := [1, 10, 11, 16, 22, 23]
theorem bits2 : optimal bits2Rows bits2Set 6 := by
  apply sound (pack := bits2Pack)
  decide +kernel
#print axioms bits2

def sites2Rows : Rows := [
  [4, 5],
  [5, 6],
  [10, 11],
  [11, 12],
  [6, 7, 8],
  [8, 9, 10],
  [0, 1, 2, 3, 15],
  [0, 1, 13, 14, 15]]
def sites2Pack : Rows := [
  [4, 5],
  [10, 11],
  [6, 7, 8],
  [0, 1, 2, 3, 15]]
def sites2Set : List Nat := [0, 5, 8, 11]
theorem sites2 : optimal sites2Rows sites2Set 4 := by
  apply sound (pack := sites2Pack)
  decide +kernel
#print axioms sites2

def bits3Rows : Rows := [
  [3, 4],
  [8, 11],
  [15, 16],
  [17, 18],
  [30, 33],
  [32, 35],
  [39, 40],
  [44, 47],
  [12, 14, 15],
  [14, 15, 17],
  [33, 34, 35],
  [34, 35, 36],
  [10, 13, 15, 17],
  [33, 35, 37, 38],
  [19, 21, 23, 25, 26],
  [22, 25, 27, 29, 31]]
def bits3Pack : Rows := [
  [3, 4],
  [8, 11],
  [15, 16],
  [17, 18],
  [30, 33],
  [32, 35],
  [39, 40],
  [44, 47],
  [19, 21, 23, 25, 26]]
def bits3Set : List Nat := [3, 8, 15, 17, 25, 30, 35, 39, 44]
theorem bits3 : optimal bits3Rows bits3Set 9 := by
  apply sound (pack := bits3Pack)
  decide +kernel
#print axioms bits3

def sites3Rows : Rows := [
  [1, 2],
  [4, 5],
  [6, 7],
  [7, 8],
  [8, 9],
  [15, 16],
  [16, 17],
  [17, 18],
  [19, 20],
  [22, 23],
  [9, 10, 11, 12, 13],
  [11, 12, 13, 14, 15]]
def sites3Pack : Rows := [
  [1, 2],
  [4, 5],
  [6, 7],
  [8, 9],
  [15, 16],
  [17, 18],
  [19, 20],
  [22, 23]]
def sites3Set : List Nat := [1, 4, 7, 9, 15, 17, 19, 22]
theorem sites3 : optimal sites3Rows sites3Set 8 := by
  apply sound (pack := sites3Pack)
  decide +kernel
#print axioms sites3

def bits4Rows : Rows := [
  [5, 6],
  [10, 13],
  [12, 15],
  [19, 20],
  [21, 22],
  [23, 24],
  [28, 31],
  [35, 36],
  [40, 43],
  [42, 45],
  [44, 47],
  [51, 52],
  [53, 54],
  [58, 61],
  [2, 4, 6, 8, 10, 12, 14, 17, 19],
  [47, 49, 50, 52, 54, 56, 58, 60, 62]]
def bits4Pack : Rows := [
  [5, 6],
  [10, 13],
  [12, 15],
  [19, 20],
  [21, 22],
  [23, 24],
  [28, 31],
  [35, 36],
  [40, 43],
  [42, 45],
  [44, 47],
  [51, 52],
  [53, 54],
  [58, 61]]
def bits4Set : List Nat := [5, 10, 12, 19, 21, 23, 28, 35, 40, 42, 44, 51, 53, 58]
theorem bits4 : optimal bits4Rows bits4Set 14 := by
  apply sound (pack := bits4Pack)
  decide +kernel
#print axioms bits4

def sites4Rows : Rows := [
  [2, 3],
  [5, 6],
  [6, 7],
  [9, 10],
  [10, 11],
  [11, 12],
  [14, 15],
  [17, 18],
  [20, 21],
  [21, 22],
  [22, 23],
  [25, 26],
  [26, 27],
  [29, 30]]
def sites4Pack : Rows := [
  [2, 3],
  [5, 6],
  [9, 10],
  [11, 12],
  [14, 15],
  [17, 18],
  [20, 21],
  [22, 23],
  [25, 26],
  [29, 30]]
def sites4Set : List Nat := [2, 6, 9, 11, 14, 17, 20, 22, 26, 29]
theorem sites4 : optimal sites4Rows sites4Set 10 := by
  apply sound (pack := sites4Pack)
  decide +kernel
#print axioms sites4

def bits5Rows : Rows := [
  [27, 28],
  [29, 30],
  [34, 37],
  [45, 46],
  [50, 53],
  [52, 55],
  [14, 17, 19, 21],
  [61, 63, 65, 66],
  [1, 3, 5, 7, 8],
  [12, 15, 17, 19, 21],
  [61, 63, 65, 67, 68],
  [1, 72, 75, 77, 79],
  [4, 7, 9, 11, 13, 15, 17, 19],
  [63, 65, 67, 69, 71, 73, 75, 76],
  [25, 26, 28, 30, 32, 34, 36, 38, 40],
  [40, 42, 44, 46, 48, 50, 52, 54, 57]]
def bits5Pack : Rows := [
  [27, 28],
  [29, 30],
  [34, 37],
  [45, 46],
  [50, 53],
  [52, 55],
  [14, 17, 19, 21],
  [61, 63, 65, 66],
  [1, 3, 5, 7, 8]]
def bits5Set : List Nat := [1, 17, 27, 29, 34, 45, 50, 52, 63]
theorem bits5 : optimal bits5Rows bits5Set 9 := by
  apply sound (pack := bits5Pack)
  decide +kernel
#print axioms bits5

def sites5Rows : Rows := [
  [13, 14],
  [14, 15],
  [17, 18],
  [22, 23],
  [25, 26],
  [26, 27],
  [7, 8, 9, 10],
  [30, 31, 32, 33],
  [0, 1, 2, 3, 4],
  [0, 36, 37, 38, 39],
  [2, 3, 4, 5, 6, 7, 8, 9],
  [31, 32, 33, 34, 35, 36, 37, 38]]
def sites5Pack : Rows := [
  [13, 14],
  [17, 18],
  [22, 23],
  [25, 26],
  [7, 8, 9, 10],
  [30, 31, 32, 33],
  [0, 1, 2, 3, 4]]
def sites5Set : List Nat := [0, 7, 14, 17, 22, 26, 31]
theorem sites5 : optimal sites5Rows sites5Set 7 := by
  apply sound (pack := sites5Pack)
  decide +kernel
#print axioms sites5

def bits6Rows : Rows := [
  [6, 9],
  [33, 34],
  [35, 36],
  [40, 43],
  [55, 56],
  [60, 63],
  [62, 65],
  [89, 90],
  [16, 18, 20, 22, 24, 27],
  [71, 72, 74, 76, 78, 80],
  [0, 3, 86, 88, 90, 92, 94],
  [0, 2, 4, 6, 8, 10, 95],
  [31, 33, 35, 37, 39, 41, 43, 45, 46],
  [50, 53, 55, 57, 59, 61, 63, 65, 67]]
def bits6Pack : Rows := [
  [6, 9],
  [33, 34],
  [35, 36],
  [40, 43],
  [55, 56],
  [60, 63],
  [62, 65],
  [89, 90],
  [16, 18, 20, 22, 24, 27],
  [71, 72, 74, 76, 78, 80]]
def bits6Set : List Nat := [6, 16, 33, 35, 40, 55, 60, 62, 71, 90]
theorem bits6 : optimal bits6Rows bits6Set 10 := by
  apply sound (pack := bits6Pack)
  decide +kernel
#print axioms bits6

def sites6Rows : Rows := [
  [3, 4],
  [16, 17],
  [17, 18],
  [20, 21],
  [27, 28],
  [30, 31],
  [31, 32],
  [44, 45],
  [8, 9, 10, 11, 12, 13],
  [35, 36, 37, 38, 39, 40]]
def sites6Pack : Rows := [
  [3, 4],
  [16, 17],
  [20, 21],
  [27, 28],
  [30, 31],
  [44, 45],
  [8, 9, 10, 11, 12, 13],
  [35, 36, 37, 38, 39, 40]]
def sites6Set : List Nat := [3, 8, 17, 20, 27, 31, 35, 44]
theorem sites6 : optimal sites6Rows sites6Set 8 := by
  apply sound (pack := sites6Pack)
  decide +kernel
#print axioms sites6

def bits7Rows : Rows := [
  [2, 5],
  [8, 11],
  [30, 33],
  [51, 52],
  [60, 63],
  [81, 82],
  [103, 104],
  [109, 110],
  [46, 49, 51, 53, 55, 57],
  [57, 59, 61, 63, 65, 66],
  [29, 31, 33, 35, 37, 39, 40],
  [72, 75, 77, 79, 81, 83, 85],
  [29, 31, 33, 35, 37, 39, 41, 42],
  [70, 73, 75, 77, 79, 81, 83, 85]]
def bits7Pack : Rows := [
  [2, 5],
  [8, 11],
  [30, 33],
  [51, 52],
  [60, 63],
  [81, 82],
  [103, 104],
  [109, 110]]
def bits7Set : List Nat := [2, 8, 33, 51, 63, 81, 103, 109]
theorem bits7 : optimal bits7Rows bits7Set 8 := by
  apply sound (pack := bits7Pack)
  decide +kernel
#print axioms bits7

def sites7Rows : Rows := [
  [1, 2],
  [4, 5],
  [15, 16],
  [25, 26],
  [30, 31],
  [40, 41],
  [51, 52],
  [54, 55]]
def sites7Pack : Rows := [
  [1, 2],
  [4, 5],
  [15, 16],
  [25, 26],
  [30, 31],
  [40, 41],
  [51, 52],
  [54, 55]]
def sites7Set : List Nat := [1, 4, 15, 25, 30, 40, 51, 54]
theorem sites7 : optimal sites7Rows sites7Set 8 := by
  apply sound (pack := sites7Pack)
  decide +kernel
#print axioms sites7

def bits8Rows : Rows := [
  [4, 7],
  [10, 13],
  [57, 58],
  [70, 73],
  [117, 118],
  [123, 124],
  [34, 36, 39],
  [91, 92, 94],
  [32, 33, 35, 37, 39],
  [36, 39, 63, 64, 67],
  [63, 64, 67, 91, 92],
  [91, 93, 95, 96, 97],
  [52, 54, 56, 58, 60, 62, 64, 67],
  [63, 64, 66, 68, 70, 72, 74, 76],
  [31, 32, 34, 36, 38, 40, 42, 44, 46],
  [82, 84, 86, 88, 90, 92, 94, 96, 99],
  [31, 33, 34, 36, 38, 40, 42, 44, 46, 48],
  [80, 82, 84, 86, 88, 90, 92, 94, 97, 99],
  [18, 20, 22, 24, 26, 28, 30, 33, 35, 37, 39],
  [91, 93, 95, 97, 98, 100, 102, 104, 106, 108, 110]]
def bits8Pack : Rows := [
  [4, 7],
  [10, 13],
  [57, 58],
  [70, 73],
  [117, 118],
  [123, 124],
  [31, 32, 34, 36, 38, 40, 42, 44, 46],
  [82, 84, 86, 88, 90, 92, 94, 96, 99],
  [18, 20, 22, 24, 26, 28, 30, 33, 35, 37, 39],
  [91, 93, 95, 97, 98, 100, 102, 104, 106, 108, 110]]
def bits8Set : List Nat := [4, 10, 33, 36, 58, 70, 82, 91, 117, 123]
theorem bits8 : optimal bits8Rows bits8Set 10 := by
  apply sound (pack := bits8Pack)
  decide +kernel
#print axioms bits8

def sites8Rows : Rows := [
  [2, 3],
  [5, 6],
  [28, 29],
  [35, 36],
  [58, 59],
  [61, 62],
  [17, 18, 19],
  [45, 46, 47],
  [18, 19, 31, 32, 33],
  [31, 32, 33, 45, 46]]
def sites8Pack : Rows := [
  [2, 3],
  [5, 6],
  [28, 29],
  [35, 36],
  [58, 59],
  [61, 62],
  [17, 18, 19],
  [45, 46, 47]]
def sites8Set : List Nat := [2, 5, 18, 28, 35, 45, 58, 61]
theorem sites8 : optimal sites8Rows sites8Set 8 := by
  apply sound (pack := sites8Pack)
  decide +kernel
#print axioms sites8

def bits9Rows : Rows := [
  [6, 9],
  [12, 15],
  [37, 38],
  [39, 40],
  [63, 64],
  [69, 70],
  [74, 77],
  [80, 83],
  [104, 107],
  [106, 109],
  [131, 132],
  [137, 138],
  [5, 7, 9],
  [137, 139, 141],
  [69, 71, 73, 74],
  [70, 73, 75, 77],
  [38, 39, 41, 43, 45],
  [101, 103, 105, 106, 107],
  [20, 23, 25, 27, 29, 31, 33, 35],
  [111, 113, 115, 117, 119, 121, 123, 124],
  [22, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45],
  [101, 103, 105, 107, 109, 111, 113, 115, 117, 119, 121, 122]]
def bits9Pack : Rows := [
  [6, 9],
  [12, 15],
  [37, 38],
  [39, 40],
  [63, 64],
  [69, 70],
  [74, 77],
  [80, 83],
  [104, 107],
  [106, 109],
  [131, 132],
  [137, 138],
  [20, 23, 25, 27, 29, 31, 33, 35],
  [111, 113, 115, 117, 119, 121, 123, 124]]
def bits9Set : List Nat := [9, 12, 20, 37, 39, 63, 70, 74, 80, 104, 106, 111, 131, 137]
theorem bits9 : optimal bits9Rows bits9Set 14 := by
  apply sound (pack := bits9Pack)
  decide +kernel
#print axioms bits9

def sites9Rows : Rows := [
  [3, 4],
  [6, 7],
  [18, 19],
  [19, 20],
  [31, 32],
  [34, 35],
  [37, 38],
  [40, 41],
  [52, 53],
  [53, 54],
  [65, 66],
  [68, 69],
  [10, 11, 12, 13, 14, 15, 16, 17],
  [55, 56, 57, 58, 59, 60, 61, 62]]
def sites9Pack : Rows := [
  [3, 4],
  [6, 7],
  [18, 19],
  [31, 32],
  [34, 35],
  [37, 38],
  [40, 41],
  [52, 53],
  [65, 66],
  [68, 69],
  [10, 11, 12, 13, 14, 15, 16, 17],
  [55, 56, 57, 58, 59, 60, 61, 62]]
def sites9Set : List Nat := [3, 6, 10, 19, 31, 34, 37, 40, 53, 55, 65, 68]
theorem sites9 : optimal sites9Rows sites9Set 12 := by
  apply sound (pack := sites9Pack)
  decide +kernel
#print axioms sites9

end ShellPack
