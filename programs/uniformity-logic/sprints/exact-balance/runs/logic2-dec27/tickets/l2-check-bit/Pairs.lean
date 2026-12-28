import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Pi

/- With a fixed prefix of j bits, the mask and the j-th window are
   precisely two free words. The final suffix never enters these samples. -/
namespace BitReview
abbrev Word (r : ℕ) := Fin r → Bool

def earlier {i j r : ℕ} (ij : i < j) (front : Word j)
    (later : Word r) (t : Fin r) : Bool :=
  if h : i+t.val < j then front ⟨i+t.val, h⟩
  else later ⟨i+t.val-j, by omega⟩

def observed {i j r : ℕ} (ij : i < j) (front : Word j)
    (s : Word r × Word r) : Word r × Word r :=
  (fun t => s.1 t ^^ earlier ij front s.2 t,
   fun t => s.1 t ^^ s.2 t)

theorem pairBijection {i j r : ℕ} (ij : i < j) (front : Word j) :
    Function.Bijective (observed (r := r) ij front) := by
  apply Finite.injective_iff_bijective.mp
  rintro ⟨x, z⟩ ⟨x', z'⟩ h
  have all (n : ℕ) (hn : n < r) :
      x ⟨n, hn⟩ = x' ⟨n, hn⟩ ∧ z ⟨n, hn⟩ = z' ⟨n, hn⟩ := by
    induction n using Nat.strongRecOn with
    | ind n ih =>
      let t : Fin r := ⟨n, hn⟩
      have tn : t.val = n := rfl
      have same : earlier ij front z t = earlier ij front z' t := by
        unfold earlier
        split
        · rfl
        · exact (ih (i+t.val-j) (by omega) (by omega)).2
      have left : (x t ^^ earlier ij front z t) =
          (x' t ^^ earlier ij front z' t) := congrFun (congrArg Prod.fst h) t
      have right : (x t ^^ z t) = (x' t ^^ z' t) :=
        congrFun (congrArg Prod.snd h) t
      rw [same, Bool.xor_left_inj] at left
      rw [left, Bool.xor_right_inj] at right
      exact ⟨left, right⟩
  exact Prod.ext (funext fun t => (all t.val t.isLt).1)
    (funext fun t => (all t.val t.isLt).2)

#print axioms pairBijection
end BitReview
