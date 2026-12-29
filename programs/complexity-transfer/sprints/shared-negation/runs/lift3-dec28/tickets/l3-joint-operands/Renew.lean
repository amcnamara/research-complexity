import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The same literal interval works for skips and increments,
including padded coordinates. Guarded exactness and upper bounds may
use different good map sets for each fixed destination. -/
namespace JointRenew

def inRange (r width extra i : ℤ) : Prop :=
  r-width < i ∧ i ≤ r+width+extra

theorem keep (r width extra i jump : ℤ) (h : 0 ≤ jump ∧ jump ≤ 1)
    (next : inRange (r+jump) width (extra-1) i) :
    inRange r width extra i := by
  unfold inRange at *
  omega

theorem groups (r s k : ℕ) (hs : 0 < s) (hk : k < s) :
    (r+k)/s = r/s ∨ (r+k)/s = r/s + 1 := by
  have lo : r/s ≤ (r+k)/s := Nat.div_le_div_right (Nat.le_add_right r k)
  have hi : (r+k)/s < r/s + 2 := by
    apply (Nat.div_lt_iff_lt_mul hs).mpr
    have hr := Nat.mod_add_div r s
    have sl := Nat.mod_lt r hs
    nlinarith
  omega

/-- A bit is learned from an old label at each sender. Votes are
per bit; no common majority over different requests is assumed. -/
theorem votes {I : Type*} [Fintype I] (G S : Finset I) (x : Prop)
    (good : Fintype.card I < 2*G.card) (upper : ∀ i ∈ G, i ∈ S → x) :
    (Fintype.card I < 2*S.card → x) ∧
    ((x → ∀ i ∈ G, i ∈ S) → (Fintype.card I < 2*S.card ↔ x)) := by
  classical
  have pass : Fintype.card I < 2*S.card → x := by
    intro h
    by_contra hn
    have dis : Disjoint G S :=
      Finset.disjoint_left.mpr (fun _ a b ↦ hn (upper _ a b))
    have h' := Finset.card_le_univ (G ∪ S)
    rw [Finset.card_union_of_disjoint dis] at h'
    omega
  refine ⟨pass, fun full ↦ ⟨pass, ?_⟩⟩
  intro hx
  have := Finset.card_le_card (show G ⊆ S from full hx)
  omega

theorem fix (n s f : ℕ) (hs : 8 ≤ s) (hn : 0 < n) (many : 16*n ≤ s*f) :
    4*(f+n) < s*f := by
  have := Nat.mul_le_mul_right f hs
  omega

/-- Leading monomials after clearing the group length, suppressing
subpolynomial factors in p/s, label width and rounding. -/
theorem price (n s : ℕ) :
    n^2*(s*n*(s^2+n) + s^3*n) = s*(2*n^3*s^2+n^4) := by ring

#print axioms keep
#print axioms groups
#print axioms votes
#print axioms fix
#print axioms price
end JointRenew
