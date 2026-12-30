import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Local equality and strictness after normalization on a routed face.
   x and y are the two endpoint bits, f is the first exit. -/
namespace PortScores

def allowed (p x y f : Bool) : Bool :=
  (!x || f) && (!y || !f) && (!p || (x == f))

def penalty (a b z t : ℝ) (x y f : Bool) : ℝ :=
  (if x && !f then a else 0) + (if y && f then b else 0) +
  (if x && y then z else 0) + (if f then t else 0) - (if x then t else 0)

def exposes (p : Bool) (a b z t : ℝ) : Prop :=
  ∀ x y f : Bool, if allowed p x y f then penalty a b z t x y f = 0
                  else 0 < penalty a b z t x y f

theorem free (a b z t : ℝ) :
    exposes false a b z t ↔
    t = 0 ∧ 0 < a ∧ 0 < b ∧ 0 < a + z ∧ 0 < b + z := by
  constructor
  · intro h
    have h0 := h false false true
    have ha := h true false false
    have hb := h false true true
    have hc := h true true false
    have hd := h true true true
    simp [allowed, penalty] at h0 ha hb hc hd
    exact ⟨h0, by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨rfl, ha, hb, hc, hd⟩ x y f
    cases x <;> cases y <;> cases f <;>
      simp [allowed, penalty] <;> linarith

theorem pinned (a b z t : ℝ) :
    exposes true a b z t ↔
    0 < t ∧ -b < t ∧ t < a ∧ t < a + z ∧ 0 < b + z := by
  constructor
  · intro h
    have h0 := h false false true
    have ha := h true false false
    have hb := h false true true
    have hc := h true true false
    have hd := h true true true
    simp [allowed, penalty] at h0 ha hb hc hd
    exact ⟨h0, by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨h0, ha, hb, hc, hd⟩ x y f
    cases x <;> cases y <;> cases f <;>
      simp [allowed, penalty] <;> linarith

theorem common (p : Bool) : exposes p 2 2 0 (if p then 1 else 0) := by
  cases p
  · rw [free]
    simp
  · rw [pinned]
    simp
    norm_num

#print axioms free
#print axioms pinned
#print axioms common
end PortScores
