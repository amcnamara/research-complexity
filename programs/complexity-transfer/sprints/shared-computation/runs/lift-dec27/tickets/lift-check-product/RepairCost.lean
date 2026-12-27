import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Algebra.Order.Field.Power
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- A finite tail bound for the path lengths used to repair the sparse charge.
   The growth and disjointness of balls in the surviving core are hand inputs. -/
namespace ProductCheck
open Finset

def ratio : ℚ := 960/961

private theorem pos : 0 < ratio := by norm_num [ratio]

private theorem cancel (j : ℕ) : (1+1/960 : ℚ)^j * ratio^j = 1 := by
  rw [← mul_pow]
  norm_num [ratio]

/-- If m terminals remain at the first pair farther than 2j, every such
    pair is paid from these m terminals, whose radius-j balls are disjoint. -/
theorem packing (j : ℕ) (a m N : ℚ) (pairs : 2*a ≤ m)
    (balls : m * (1+1/960 : ℚ)^j ≤ N) : 2*a ≤ N * ratio^j := by
  have bound := mul_le_mul_of_nonneg_right balls (pow_pos pos j).le
  rw [mul_assoc, cancel, mul_one] at bound
  exact pairs.trans bound

/-- A sufficient fixed truncation depth, without asymptotic notation. -/
theorem depth (p : ℕ) (T : ℚ) (enough : 4*961*960*T ≤ p) :
    4*961*T * ratio^p ≤ 1 := by
  have growth := one_add_mul_le_pow (by norm_num : (-2:ℚ) ≤ 1/960) p
  have bound : 4*961*T ≤ (1+1/960:ℚ)^p := by linarith
  exact (mul_le_mul_of_nonneg_right bound (pow_pos pos p).le).trans (cancel p).le

private theorem layer (d H : ℕ) (bound : d ≤ H) :
    (d:ℚ) ≤ 2 * ∑ j ∈ range H, if 2*j < d then (1:ℚ) else 0 := by
  rw [sum_boole]
  have sub : range ((d+1)/2) ⊆ (range H).filter (fun j => 2*j < d) := by
    intro j hj
    rw [mem_range] at hj
    exact mem_filter.mpr ⟨mem_range.mpr (by omega), by omega⟩
  have cnt := card_le_card sub
  rw [card_range] at cnt
  have exactCount : d ≤ 2 * ((range H).filter (fun j => 2*j < d)).card := by omega
  exact_mod_cast exactCount

private theorem geometric (N : ℚ) (n0 : 0 ≤ N) (p H : ℕ) (f : ℕ → ℚ)
    (bound : ∀ j, f j ≤ N*ratio^j) :
    ∑ j ∈ range H, f (p+j) ≤ 961*N*ratio^p := by
  have aux (k : ℕ) : (∑ j ∈ range k, f (p+j)) + 961*N*ratio^(p+k) ≤ 961*N*ratio^p := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [sum_range_succ, ← Nat.add_assoc, pow_succ]
      have step : 961*N*ratio^(p+k)*ratio = 960*N*ratio^(p+k) := by
        unfold ratio
        ring
      linarith only [ih, bound (p+k), step]
  have nn : 0 ≤ 961*N*ratio^(p+H) := by have := pos; positivity
  exact (le_add_of_nonneg_right nn).trans (aux H)

/-- d records the distance of each chosen pair. H bounds all distances.
    The estimate covers empty lists and coincident endpoints as well. -/
theorem pathSum {ι : Type} (pairs : Finset ι) (d : ι → ℕ) (H p : ℕ) (N w : ℚ)
    (n0 : 0 ≤ N) (many : 2*(pairs.card:ℚ) ≤ w) (size : ∀ i ∈ pairs, d i ≤ H)
    (tail : ∀ j : ℕ, 2*((pairs.filter (fun i => 2*j < d i)).card:ℚ) ≤ N * ratio^j) :
    ∑ i ∈ pairs, (d i : ℚ) ≤ p*w + 961*N*ratio^p := by
  let f (j : ℕ) : ℚ := 2*((pairs.filter (fun i => 2*j < d i)).card:ℚ)
  have first : ∑ j ∈ range p, f j ≤ (p:ℚ)*w := by
    rw [← nsmul_eq_mul]
    conv_rhs => rw [← card_range p]
    apply sum_le_card_nsmul
    intro j _
    have c : ((pairs.filter (fun i => 2*j < d i)).card:ℚ) ≤ pairs.card := by
      exact_mod_cast card_le_card (filter_subset _ pairs)
    dsimp [f]
    linarith
  calc
    _ ≤ ∑ i ∈ pairs, 2*∑ j ∈ range (p+H), if 2*j < d i then (1:ℚ) else 0 :=
      sum_le_sum fun i hi => layer (d i) (p+H) ((size i hi).trans (by omega))
    _ = ∑ j ∈ range (p+H), f j := by
      rw [← mul_sum, sum_comm, mul_sum]
      simp only [sum_boole, f]
    _ ≤ _ := by
      rw [sum_range_add]
      exact add_le_add first (geometric N n0 p H f tail)

/-- Rationals keep the fractions exact. a is the common outside-charge
    and deletion rate, U the fringe size, D the deletion count, w the
    core terminal budget and B the sum of pairing distances. -/
theorem debit (N a β p z D U w B t : ℚ) (n0 : 0 ≤ N) (p0 : 0 ≤ p)
    (small : 4*(81+83*p)*a ≤ β) (large : 2*(p+1) ≤ β*N)
    (decay : 4*961*z ≤ β) (floorBound : 640*β*N ≤ t)
    (deleted : D ≤ a*N) (discard : U ≤ 80*D)
    (weight : w ≤ a*N+1+2*D+U)
    (pairCost : B ≤ p*w+961*N*z) :
    640*(D+U+B+1) ≤ t := by
  have wt : w ≤ 1+83*a*N := by linarith
  linarith only [deleted, discard, pairCost, mul_le_mul_of_nonneg_left wt p0,
    mul_le_mul_of_nonneg_right small n0, mul_le_mul_of_nonneg_right decay n0,
    large, floorBound]

end ProductCheck

#print axioms ProductCheck.packing
#print axioms ProductCheck.depth
#print axioms ProductCheck.pathSum
#print axioms ProductCheck.debit
