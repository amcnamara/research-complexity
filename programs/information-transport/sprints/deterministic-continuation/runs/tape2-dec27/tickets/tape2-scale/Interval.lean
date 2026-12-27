import Std

/-! A sorted table of residuals is enough to update two endpoints per column. -/
namespace Residual
abbrev Row := Nat → Bool

def Agree (u v : Row) (n : Nat) : Prop := ∀ k, k < n → u k = v k
def Before (u v : Row) : Prop :=
  ∀ k, Agree u v k → u k = true → v k = true

theorem extend (u v : Row) (n : Nat) :
    Agree u v (n+1) ↔ Agree u v n ∧ u n = v n := by
  constructor
  · intro h
    exact ⟨fun k hk => h k (by omega), h n (by omega)⟩
  · rintro ⟨a,b⟩ k hk
    by_cases e : k = n
    · exact e.symm ▸ b
    · exact a k (by omega)

theorem interval (u v w query : Row) (uv : Before u v) (vw : Before v w)
    (n : Nat) (l : Agree u query n) (r : Agree w query n) :
    Agree v query n := by
  induction n with
  | zero => exact fun k hk => False.elim (by omega)
  | succ n ih =>
    obtain ⟨a, b⟩ := (extend u query n).mp l
    obtain ⟨c, d⟩ := (extend w query n).mp r
    have mid := ih a c
    refine (extend v query n).mpr ⟨mid, ?_⟩
    cases e : query n with
    | true =>
      exact uv n (fun i hi => (a i hi).trans (mid i hi).symm) (b.trans e)
    | false =>
      cases g : v n with
      | false => rfl
      | true =>
        have h := vw n (fun i hi => (mid i hi).trans (c i hi).symm) g
        rw [h, e] at d
        contradiction

/-- The list can name either polarity. The matching test must be exact. -/
theorem verdict (law : Row → Bool) (color : Bool) (rows : List Row) (n : Nat)
    (complete : ∀ z, law z = color ↔ ∃ x ∈ rows, Agree x z n)
    (z : Row) (hit : Bool) (test : hit = true ↔ ∃ x ∈ rows, Agree x z n) :
    (if hit then color else !color) = law z := by
  have h := (complete z).trans test.symm
  cases hit <;> cases color <;> cases e : law z <;> simp [e] at h ⊢

#print axioms interval
#print axioms verdict
end Residual
