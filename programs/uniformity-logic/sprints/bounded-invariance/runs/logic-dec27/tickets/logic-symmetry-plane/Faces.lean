import Std

namespace PlaneFaces

-- m is the number of grid intervals per axis. f is the sense of a
-- full selected face at its lower left corner. At an interior vertex
-- a planar outgoing/incoming split forces opposite senses.
def Fits (m : Nat) (f : Nat → Nat → Bool) : Prop :=
  ∀ x y u v : Nat, x < m → y < m → u < m → v < m →
    x % 2 = y % 2 →
    (u + 1 = x ∨ x + 1 = u) → (v + 1 = y ∨ y + 1 = v) →
    f x y = !(f u v)

theorem evenFaces {m : Nat} {f : Nat → Nat → Bool} (h : Fits m f) (b : Nat) :
    ∀ x y, x + y ≤ b → x < m → y < m → x % 2 = 0 → y % 2 = 0 →
      f x y = f 0 0 := by
  induction b with
  | zero =>
    intro x y ht _ _ _ _
    have hx : x = 0 := by omega
    have hy : y = 0 := by omega
    rw [hx, hy]
  | succ b ih =>
    intro x y ht hx hy ex ey
    by_cases xx : 2 ≤ x
    · let v := if y = 0 then 1 else y-1
      have hv : (v + 1 = y ∨ y + 1 = v) ∧ v < m ∧ v % 2 = 1 := by
        unfold v
        split <;> omega
      have a := h x y (x-1) v hx hy (by omega) hv.2.1 (by omega) (by omega) hv.1
      have d := h (x-1) v (x-2) y (by omega) hv.2.1 (by omega) hy
        (by omega) (by omega) (by omega)
      rw [a, d, Bool.not_not]
      exact ih (x-2) y (by omega) (by omega) hy (by omega) ey
    · have hx0 : x = 0 := by omega
      subst x
      by_cases yy : 2 ≤ y
      · have a := h 0 y 1 (y-1) hx hy (by omega) (by omega)
          (by omega) (by omega) (by omega)
        have d := h 1 (y-1) 0 (y-2) (by omega) (by omega) hx (by omega)
          (by omega) (by omega) (by omega)
        rw [a, d, Bool.not_not]
        exact ih 0 (y-2) (by omega) hx (by omega) rfl (by omega)
      · have hy0 : y = 0 := by omega
        rw [hy0]

theorem forced {m : Nat} {f : Nat → Nat → Bool} (h : Fits m f)
    (x y : Nat) (hx : x < m) (hy : y < m) (hp : x % 2 = y % 2) :
    f x y = if x % 2 = 0 then f 0 0 else !(f 0 0) := by
  split
  · exact evenFaces h (x+y) x y (by omega) hx hy (by omega) (by omega)
  · have a := h x y (x-1) (y-1) hx hy (by omega) (by omega)
      hp (by omega) (by omega)
    rw [a, evenFaces h (x+y) (x-1) (y-1) (by omega) (by omega)
      (by omega) (by omega) (by omega)]

#print axioms forced

end PlaneFaces
