import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The structural counts hold at all the boundaries at once.
The hypotheses in this file separate the incidence estimates from
the rebuilding argument. -/
namespace Grouped
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- The extra loss bound holds at a single fixed point. -/
theorem closure (f : Finset I → Finset I) (seed : Finset I)
    (s a : ℕ) (base : 8*seed.card ≤ s) (small : 8*a ≤ s)
    (mono : Monotone f) (init : seed ⊆ f seed)
    (loss : ∀ A, seed ⊆ A → 4*A.card ≤ s → (f A \ seed).card ≤ a) :
    ∃ A, seed ⊆ A ∧ 4*A.card ≤ s ∧ (A \ seed).card ≤ a ∧ f A = A := by
  classical
  let valid (A : Finset I) := seed ⊆ A ∧ 4*A.card ≤ s ∧ A ⊆ f A
  let all := Finset.univ.filter valid
  have ne : all.Nonempty :=
    ⟨seed, Finset.mem_filter.mpr ⟨Finset.mem_univ _, Finset.Subset.refl _, by omega, init⟩⟩
  obtain ⟨A,ha,big⟩ := all.exists_max_image Finset.card ne
  have h : valid A := (Finset.mem_filter.mp ha).2
  have next := Finset.Subset.trans h.1 h.2.2
  have bound := loss A h.1 h.2.1
  have c := Finset.card_sdiff_add_card_eq_card next
  have keep : f A ∈ all :=
    Finset.mem_filter.mpr ⟨Finset.mem_univ _,next,by omega,mono h.2.2⟩
  have eq := (Finset.eq_of_subset_of_card_le h.2.2 (big _ keep)).symm
  exact ⟨A,h.1,h.2.1,eq ▸ bound,eq⟩

/-- Allow both original endpoint defect sets in addition to the
interior faults. All three sets can be charged, even if they overlap. -/
theorem exposure (s b p H a marked dest : ℕ) (pos : 0 < s)
    (large : s ≤ p) (scale : 1000*b*(H+1)*p ≤ a*s)
    (paths : marked ≤ 6*b*(H+1)*p) (lost : dest*s ≤ 4*marked) :
    1000*dest ≤ 24*a ∧ 3*b+dest ≤ a := by
  have small : 1000*b ≤ a := by
    apply Nat.le_of_mul_le_mul_right _ pos
    nlinarith [Nat.mul_le_mul_left b large, Nat.zero_le (b*H*p)]
  have count : 1000*dest ≤ 24*a := by
    apply Nat.le_of_mul_le_mul_right _ pos
    nlinarith
  exact ⟨count, by omega⟩

/-- Counting bad lane incidences in all good edges of a rebuilding list. -/
theorem rebuild (K a incidences lanes : ℕ) (pos : 0 < K)
    (hit : lanes*K ≤ 4*incidences) (all : incidences ≤ 3*a*K) :
    lanes ≤ 12*a := by
  apply Nat.le_of_mul_le_mul_right _ pos
  nlinarith

/-- Never require an honest voter to supply a bit at a false index. -/
theorem safe_vote (K x y positive : ℕ)
    (sources : 8*x < K) (delivery : 4*y < K)
    (vote : K < 2*positive) : x+y < positive := by omega

theorem true_vote (K x y positive : ℕ)
    (sources : 8*x < K) (delivery : 4*y < K)
    (all : K ≤ x+y+positive) : K < 2*positive := by omega

/-- The additive bound along one route does not accumulate over the other
routes. The last exchange is local to one destination center. -/
theorem fine_first (s a b H last : ℕ) (pos : 0 < s)
    (small : 100000*a*(H+1) ≤ s) (defects : b ≤ a) (gather : 2*last ≤ s) :
    8*(12*a+b) ≤ s ∧ 4*((1+14*H)*a) < s ∧ (1+14*H)*a + last < s := by
  constructor
  · nlinarith [Nat.zero_le (a*H)]
  constructor <;> nlinarith [Nat.zero_le (a*H)]

/-- Normalize p to s and drop only constant and logarithmic factors.
There are n = s³ positions, n/s² outer trials, n/s small renewals
and n/s² large renewals per trial. -/
theorem price (s : ℕ) :
    s * (s^3 * s^2 * s^3 * s + s^2 * s * s^3 * s^3 +
      s * s^3 * s^5) = 3 * s^10 := by ring

#print axioms closure
#print axioms exposure
#print axioms rebuild
#print axioms safe_vote
#print axioms true_vote
#print axioms fine_first
#print axioms price
end Grouped
