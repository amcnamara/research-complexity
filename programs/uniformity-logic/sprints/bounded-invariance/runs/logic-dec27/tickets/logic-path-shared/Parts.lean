/- Counts within one part.  N is its size and the i-th entry is the
   number of ranks detecting the i-th separate orbit test. -/
import Std
namespace SharedParts

def pairs (N x : Int) := 2*x*(N-x)
def sq (x : Int) := x*x

private theorem nonneg (z : Int) : 0 ≤ z*z := by
  by_cases h : 0 ≤ z
  · exact Int.mul_nonneg h h
  have t : 0 ≤ -z := by omega
  simpa only [Int.neg_mul_neg] using Int.mul_nonneg t t

theorem split (N : Int) (xs : List Int) :
    (xs.map (pairs N)).sum - pairs N xs.sum = 2*(sq xs.sum - (xs.map sq).sum) := by
  have e : (xs.map (pairs N)).sum = 2*xs.sum*N - 2*(xs.map sq).sum := by
    induction xs with
    | nil => simp
    | cons x xs ih =>
      simp only [List.map_cons, List.sum_cons, ih, pairs, sq, Int.add_mul,
        Int.mul_add, Int.mul_sub, Int.mul_assoc]
      omega
  rw [e]
  simp only [pairs, sq, Int.mul_sub, Int.mul_assoc]
  omega

theorem light (m : Int) (xs : List Int) (bounded : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ m) :
    (xs.map sq).sum ≤ m * xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have ⟨lo, hi⟩ := bounded x (by simp)
    have a := Int.mul_le_mul_of_nonneg_right hi lo
    have b := ih (fun y hy => bounded y (List.mem_cons_of_mem _ hy))
    simp only [sq, List.map_cons, List.sum_cons, Int.mul_add]
    omega

/-- The largest single-orbit count inherits near balance when the cross
    charge is small. Every term is in units with denominator N squared. -/
theorem dominant (N m : Int) (xs : List Int) (hm : 0 ≤ m) (hp : m ≤ xs.sum)
    (bounded : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ m) :
    sq (N-2*m) ≤ 2*sq (N-2*xs.sum) +
      4*((xs.map (pairs N)).sum - pairs N xs.sum) := by
  rw [split]
  have a := light m xs bounded
  have b := Int.mul_nonneg hm (show 0 ≤ xs.sum - m from by omega)
  have c := nonneg (N - 4*xs.sum + 2*m)
  have two (x : Int) : 2*x = x+x := by omega
  have four (x : Int) : 4*x = (x+x)+(x+x) := by omega
  simp only [two, four] at c ⊢
  simp only [sq, Int.sub_mul, Int.mul_sub, Int.mul_add, Int.add_mul, Int.mul_assoc,
    Int.mul_comm, Int.mul_left_comm] at a b c ⊢
  omega

#print axioms split
#print axioms light
#print axioms dominant
end SharedParts
