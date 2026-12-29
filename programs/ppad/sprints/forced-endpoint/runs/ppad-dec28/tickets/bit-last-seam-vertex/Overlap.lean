import Mathlib.Data.Int.Basic

namespace SeamOverlap

def ref (A T P N : ℤ) := max (max A T) (min P N)
def up (A T P N r k : ℤ) := ref (A+r) T (P+k) (N+r-k)
def dn (A T P N r k : ℤ) := ref A (T-r) (P-r+k) (N-k)

theorem steps (A T P N : ℤ) :
    up A T P N 0 0 = ref A T P N ∧ dn A T P N 0 0 = ref A T P N ∧
    up A T P N 6 3 ≥ ref (A+3) T (P+3) (N+3) ∧
    dn A T P N 6 3 ≤ ref A T (P-3) (N-3) := by
  unfold up dn ref
  omega

-- An envelope four more steps from its end differs by at least two
-- more units if the first one already differs in the relevant direction.
theorem raises (A T P N r k : ℤ) (h : ref A T P N < up A T P N r k) :
    ref A T P N + 3 ≤ up A T P N (r+4) (k+2) := by
  unfold up ref at *
  omega

theorem falls (A T P N r k : ℤ) (h : dn A T P N r k < ref A T P N) :
    dn A T P N (r+4) (k+2) ≤ max A (ref A T P N - 3) := by
  unfold dn ref at *
  omega

-- B is the current reference height, C the later pair.
theorem hidesUp (B C A T P N r k : ℤ) (hb : B = ref A T P N)
    (h : B < up A T P N r k) (hc : C ≤ B+3) :
    min C (up A T P N (r+4) (k+2)) = C := by
  subst B
  have := raises A T P N r k h
  omega

theorem hidesDn (B C A T P N r k : ℤ) (hb : B = ref A T P N)
    (h : dn A T P N r k < B) (hc : B-3 ≤ C) (ha : A ≤ C) :
    max C (dn A T P N (r+4) (k+2)) = C := by
  subst B
  have := falls A T P N r k h
  omega

theorem quantity (a g m : ℤ) (ha : 288 ≤ a)
    (hg : g = (2*a-12)/7) (hm : m = a-3) :
    let u := 1+(m-6-(g-1))/4
    let l := 1+(m-6-(2*g-3))/4
    2 ≤ g ∧ g ≤ l+u ∧ 1 ≤ l ∧ 1 ≤ u ∧
      l ≤ a/4 ∧ u ≤ a/4 ∧ a/4+g ≤ a-(m+1)/4-1 := by
  omega

theorem distance (D g : ℤ) (h : 2*g-3 ≤ D) :
    g-1 ≤ (D+1)/2 := by omega

#print axioms steps
#print axioms raises
#print axioms falls
#print axioms hidesUp
#print axioms hidesDn
#print axioms quantity
#print axioms distance

end SeamOverlap
