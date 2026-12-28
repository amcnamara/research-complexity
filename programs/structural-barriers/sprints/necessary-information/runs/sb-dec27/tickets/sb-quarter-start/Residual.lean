import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite implications of two accepting rates. The work sites and
   the pinning of virtual positions are hand-proved hypotheses. -/
namespace Residual

theorem independent {i j x y : ℤ} (ne : i ≠ j)
    (a : i * x + y = 0) (b : j * x + y = 0) : x = 0 ∧ y = 0 := by
  have h : (i-j)*x = 0 := by
    rw [sub_mul]
    linarith
  have hx := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr ne)
  rw [hx] at a
  exact ⟨hx, by simpa using a⟩

theorem receiver (idx h e base i rem : ℤ) :
    base + i * ((h + idx + e) - idx) + rem = base + i*h + rem + i*e := by
  ring

theorem spend (g e d i h f : ℤ) :
    g + e - (d - i*h) - i*(h+f) = g-d + (e-i*f) := by
  ring

/-- When there is a later selected column, two equalities are supplied
    per rate, one by its mate and one by total length. -/
theorem afterRow {i j d e f g : ℤ} (ne : i ≠ j)
    (h1 : i*e + f = 0) (h2 : j*e + f = 0)
    (k1 : g - i*d = 0) (k2 : g - j*d = 0) :
    d = 0 ∧ e = 0 ∧ f = 0 ∧ g = 0 := by
  obtain ⟨he,hf⟩ := independent ne h1 h2
  obtain ⟨hd,hg⟩ := independent (x := d) (y := -g) ne (by linarith) (by linarith)
  exact ⟨hd, he, hf, by linarith⟩

theorem inRow {i j d e f g : ℤ} (ne : i ≠ j)
    (h1 : i*e + g = 0) (h2 : j*e + g = 0)
    (k1 : f = i*d) (k2 : f = j*d) :
    d = 0 ∧ e = 0 ∧ f = 0 ∧ g = 0 := by
  obtain ⟨hd,he,hg,hf⟩ := afterRow ne h1 h2 (d := d) (g := f)
    (by linarith) (by linarith)
  exact ⟨hd,he,hf,hg⟩

theorem late {i j L d e f g : ℤ} (ne : i ≠ j) (pos : 0 < L)
    (h1 : i*d + L*(e+f+g) = 0) (h2 : j*d + L*(e+f+g) = 0)
    (columns : d = 0 → e = 0 ∧ f = 0) :
    d = 0 ∧ e = 0 ∧ f = 0 ∧ g = 0 := by
  obtain ⟨hd,h⟩ := independent ne h1 h2
  obtain ⟨he,hf⟩ := columns hd
  rw [he,hf] at h
  have hg := (mul_eq_zero.mp h).resolve_left (ne_of_gt pos)
  exact ⟨hd,he,hf,by linarith⟩

#print axioms independent
#print axioms receiver
#print axioms spend
#print axioms afterRow
#print axioms inRow
#print axioms late
end Residual
