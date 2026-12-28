import Mathlib.Data.Nat.Basic
import Mathlib.Data.List.Basic
import Mathlib.Tactic.Ring

namespace Sparse

/-- A gap in a prescribed finite list of scales. A mark on the right edge
occupies that gap, a mark on the left edge does not. -/
theorem gap (b : ℕ) (hb : 1 ≤ b) (ds : List ℕ) (t : ℕ) :
    ∃ j ≤ ds.length, ∀ v ∈ ds, v ≤ b^j*t ∨ b^(j+1)*t < v := by
  suffices h : ∀ (k : ℕ) (a : List ℕ) (r : ℕ), a.length ≤ k →
      ∃ j ≤ k, ∀ v ∈ a, v ≤ b^j*r ∨ b^(j+1)*r < v from
    h _ ds t le_rfl
  intro k
  induction k with
  | zero =>
    intro a r h
    have : a = [] := by simpa using h
    subst a
    exact ⟨0,le_rfl, by simp⟩
  | succ k ih =>
    intro a r h
    by_cases clear : ∀ v ∈ a, v ≤ r ∨ b*r < v
    · exact ⟨0, Nat.zero_le _, by simpa using clear⟩
    push_neg at clear
    obtain ⟨w,hw,_,hi⟩ := clear
    obtain ⟨j,le,empty⟩ := ih (a.erase w) (b*r) (by
      rw [List.length_erase_of_mem hw]
      omega)
    refine ⟨j+1,by omega,?_⟩
    intro v hv
    by_cases eq : v = w
    · left
      have pos : 1 ≤ b^j := Nat.one_le_pow _ _ hb
      rw [pow_succ,Nat.mul_assoc,eq]
      exact hi.trans (Nat.le_mul_of_pos_left _ pos)
    · have ev := empty v ((List.mem_erase_of_ne eq).mpr hv)
      rw [show b^(j+1+1)*r = b^(j+1)*(b*r) by ring,
          show b^(j+1)*r = b^j*(b*r) by ring]
      exact ev

/-- Inputs from the two binary concatenation equations. The notation
y is actual height, u completes the input after the first frame. -/
theorem project {n y u o e m a r G : ℕ}
    (len : n = o+2*e+2+2*m+1+a)
    (low : y ≤ u) (high : u ≤ 2^(n-o))
    (top : 2^(n-o) ≤ y+2^(e+2*m+1+a+1)) (inner : u ≤ y+2^(m+a+1))
    (du : 2^(2*m+1+a) ∣ u) (dy : 2^a ∣ y)
    (first : o+2*e+2 ≤ r ∨ 2*G < o+2*e+2)
    (second : o+2*e+2+2*m+1 ≤ r ∨ 2*G < o+2*e+2+2*m+1) :
    ∃ z : ℕ, y ≤ z ∧ z ≤ y+2^(n-G) ∧ z ≤ 2^n ∧
      (2^(n-r) ∣ z ∨ z = 2^(n-o)) := by
  have h : 2^(n-o) ≤ 2^n := Nat.pow_le_pow_right (by decide) (by omega)
  rcases first with small | big
  · rcases second with done' | late
    · exact ⟨y,le_rfl,Nat.le_add_right _ _,by omega,
         Or.inl (dvd_trans (Nat.pow_dvd_pow _ (by omega : n-r ≤ a)) dy)⟩
    · have b := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : m+a+1 ≤ n-G)
      exact ⟨u,low,by omega,by omega,
         Or.inl (dvd_trans (Nat.pow_dvd_pow _ (by omega : n-r ≤ 2*m+1+a)) du)⟩
  · have b := Nat.pow_le_pow_right (by decide : 0 < 2)
      (by omega : e+2*m+1+a+1 ≤ n-G)
    exact ⟨2^(n-o),by omega,by omega,h,Or.inr rfl⟩

#print axioms gap
#print axioms project
end Sparse
