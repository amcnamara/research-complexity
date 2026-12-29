import Mathlib.Data.Nat.Basic

namespace Steer

/-- The three binary coordinates of a residue. -/
def bits (r : ℕ) : ℕ × ℕ × ℕ := (r%2, r/2%2, r/4%2)

theorem setState (n a b c : ℕ) (pos : 7 ≤ n)
    (x : a ≤ 1) (y : b ≤ 1) (z : c ≤ 1) :
    ∃ j, j ≤ 7 ∧ bits (n-j) = (a,b,c) := by
  let r := a+2*b+4*c
  refine ⟨(n-r)%8, by omega, ?_⟩
  unfold bits
  dsimp [r]
  apply Prod.ext
  · dsimp
    omega
  · apply Prod.ext <;> dsimp <;> omega

theorem near (x y u v W : ℕ) (bound : 2 ≤ W)
    (exact : x ≤ y+1 ∧ y ≤ x+1)
    (test : v ≤ x+W ∧ x ≤ v+W)
    (reach : u ≤ v+4*W ∧ v ≤ u+4*W) :
    u ≤ y+8*W ∧ y ≤ u+8*W := by omega

theorem pairwise {α : Type} (a b c : α → Prop) (x y : α)
    (one : a x → a y → x=y) (two : b x → b y → x=y)
    (three : c x → c y → x=y)
    (left : (a x ∧ b x) ∨ (a x ∧ c x) ∨ (b x ∧ c x))
    (right : (a y ∧ b y) ∨ (a y ∧ c y) ∨ (b y ∧ c y)) :
    x=y := by
  rcases left with ⟨i,j⟩|⟨i,j⟩|⟨i,j⟩ <;>
    rcases right with ⟨l,h⟩|⟨l,h⟩|⟨l,h⟩ <;> first
      | exact one ‹a x› ‹a y›
      | exact two ‹b x› ‹b y›
      | exact three ‹c x› ‹c y›

/-- Two coordinates staying at their centres preserve a strict majority. -/
theorem held (x y v W : ℕ) (pos : 2 ≤ W)
    (nearby : y ≤ x+2 ∧ x ≤ y+2)
    (test : v ≤ y+W ∧ y ≤ v+W) : v ≤ x+4*W ∧ x ≤ v+4*W := by omega

#print axioms setState
#print axioms near
#print axioms pairwise
#print axioms held
end Steer
