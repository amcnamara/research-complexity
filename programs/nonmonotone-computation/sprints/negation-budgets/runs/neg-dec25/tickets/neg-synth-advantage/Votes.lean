import Std

/- Finite counts for selector.md, tapes.md and host.md. -/
namespace Votes

/-- With k a score in [0,u], a sliding positive list has k+d*f
    successes. Count the u-k negative votes and then replicate. -/
theorem component (u d k z : Nat) (hk : k ≤ u) (f : Bool) :
    z*(k + d*f.toNat + (u-k)) = z*u + (z*d)*f.toNat := by
  rw [show k + d*f.toNat + (u-k) = u+d*f.toNat by omega,
      Nat.mul_add, Nat.mul_assoc]

/-- OR appends V-D ones. The combined lists before padding have
    length 2U+V, U ones on false and at least U+D on true. -/
theorem disjunction {U V D y : Nat} (hv : D ≤ V) (answer : Prop)
    (yes : answer → U+D ≤ y) (no : ¬answer → y = U) :
    let votes := y+(V-D)
    let length := 2*U+V+(V-D)
    (answer → length+D ≤ 2*votes) ∧ (¬answer → 2*votes+D ≤ length) := by
  dsimp
  constructor
  · intro a
    have := yes a
    omega
  · intro a
    have := no a
    omega

/-- AND appends V-D zeros. Only the drop on a false component
    is needed. The individual false counts can vary. -/
theorem conjunction {U V D y : Nat} (hv : D ≤ V) (answer : Prop)
    (yes : answer → y = U+V) (no : ¬answer → y+D ≤ U+V) :
    let length := 2*U+V+(V-D)
    (answer → length+D ≤ 2*y) ∧ (¬answer → 2*y+D ≤ length) := by
  dsimp
  constructor
  · intro a
    have := yes a
    omega
  · intro a
    have := no a
    omega

/-- At most a factor two of monotone size plus two is lost per
    exposed variable on a suitable slice. Costs are indexed by the
    values already assigned in reverse order. -/
theorem slice (M : List Bool → Nat) (base : List Bool) (n : Nat)
    (step : ∀ t, t.length < base.length+n →
      M t+2 ≤ (M (false::t)+2)+(M (true::t)+2)) :
    ∃ v : List Bool, v.length = n ∧
      M base+2 ≤ 2^n * (M (v ++ base)+2) := by
  induction n generalizing base with
  | zero => exact ⟨[], rfl, by simp⟩
  | succ n ih =>
    have easy : ∃ b : Bool, M base+2 ≤ 2*(M (b::base)+2) := by
      have split := step base (by omega)
      by_cases h : M base+2 ≤ 2*(M (false::base)+2)
      · exact ⟨false,h⟩
      · exact ⟨true, by omega⟩
    obtain ⟨b, hb⟩ := easy
    obtain ⟨v, hv, hc⟩ := ih (b::base) (fun t h =>
      step t (by simp only [List.length_cons] at h; omega))
    refine ⟨v ++ [b], by simp [hv], ?_⟩
    rw [List.append_assoc, Nat.pow_succ', Nat.mul_assoc]
    exact Nat.le_trans hb (Nat.mul_le_mul_left 2 hc)

/-- Scale the width bound by the observed signed majority gap.
    V is a cap on the number of nonconstant guards. -/
theorem light {T V W J G : Nat} (hw : 0 < W)
    (quota : T ≤ V/W) (gap : G ≤ 2*W) (few : V ≤ 4*J) :
    T*G ≤ 8*J := by
  have bound := (Nat.le_div_iff_mul_le hw).mp quota
  have eq : T*(2*W) = 2*(T*W) := by rw [Nat.mul_left_comm]
  have := Nat.mul_le_mul_left T gap
  omega

#print axioms component
#print axioms disjunction
#print axioms conjunction
#print axioms slice
#print axioms light
end Votes
