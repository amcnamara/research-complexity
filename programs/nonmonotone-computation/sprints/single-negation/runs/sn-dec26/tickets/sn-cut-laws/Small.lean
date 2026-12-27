import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! The deficit intersection obstruction for a list of length N + 7.
    A vertex is one class of identical smaller-side patterns on draws
    of positive deficit. Its size counts the original positions. -/
namespace SmallCuts
open Finset
open scoped Classical

variable {I K : Type*} [Fintype I]

def mass (w : I → ℝ) (x y : I → Bool) : ℝ :=
  ∑ i, if x i && y i then w i else 0

def edge (w : I → ℝ) (p : K → I → Bool) (side : K → Bool) (x y : K) : Prop :=
  side x ≠ side y ∧ mass w (p x) (p y) = 0

theorem flip {w : I → ℝ} {p : K → I → Bool} {side : K → Bool} {x y : K}
    (h : edge w p side x y) : edge w p side y x := by
  refine ⟨Ne.symm h.1, ?_⟩
  simpa only [mass, Bool.and_comm] using h.2

private theorem point (t : ℝ) (ht : 0 ≤ t) (u v a b : Bool) :
    (if v && a then t else 0) + (if v && b then t else 0) +
    (if v && u then t else 0) ≤
    (if v && v then t else 0) + (if a && b then t else 0) +
    (if u && a then t else 0) + (if u && b then t else 0) := by
  cases u <;> cases v <;> cases a <;> cases b <;> simp <;> linarith

theorem cover (w : I → ℝ) (p : K → I → Bool) (side : K → Bool)
    (s : ℝ) (small : s < 1) (pos : ∀ i, 0 ≤ w i)
    (diag : ∀ a, mass w (p a) (p a) = s+1)
    (within : ∀ a b, a ≠ b → side a = side b → mass w (p a) (p b) = s)
    (cross : ∀ a b, side a ≠ side b →
      mass w (p a) (p b) = 0 ∨ mass w (p a) (p b) = 1)
    {u a b : K} (ha : edge w p side u a) (hb : edge w p side u b)
    (ne : a ≠ b) (v : K) (same : side v = side u) :
    edge w p side v a ∨ edge w p side v b := by
  by_cases e : v = u
  · exact .inl (e.symm ▸ ha)
  have ca : side v ≠ side a := same ▸ ha.1
  have cb : side v ≠ side b := same ▸ hb.1
  rcases cross v a ca with za | va
  · exact .inl ⟨ca,za⟩
  rcases cross v b cb with zb | vb
  · exact .inr ⟨cb,zb⟩
  have se : side a = side b := by
    revert ca cb
    cases side v <;> cases side a <;> cases side b <;> simp
  have bound := sum_le_sum (s := (univ : Finset I))
    (fun i _ => point (w i) (pos i) (p u i) (p v i) (p a i) (p b i))
  simp only [sum_add_distrib] at bound
  have gap := within v u e same
  have both := within a b ne se
  have ua := ha.2
  have ub := hb.2
  have vv := diag v
  unfold mass at va vb gap both ua ub vv
  linarith

variable [Fintype K]

theorem matching (side : K → Bool) (size : K → ℕ) (link : K → K → Prop) (m : ℕ)
    (big : 1 ≤ m) (sym : ∀ a b, link a b → link b a)
    (total : ∀ u, (∑ v, if side v = side u then size v else 0) = 2*m)
    (quota : ∀ a, size a + (∑ v, if link a v then size v else 0) = m-1)
    (covered : ∀ u a b, link u a → link u b → a ≠ b →
      ∀ v, side v = side u → link v a ∨ link v b)
    (u a b : K) (ha : link u a) (hb : link u b) : a = b := by
  by_contra ne
  have le (v : K) : (if side v = side u then size v else 0) ≤
      (if link a v then size v else 0) + (if link b v then size v else 0) := by
    split
    · rename_i e
      rcases covered u a b ha hb ne v e with l | l
      · rw [if_pos (sym v a l)]
        omega
      · rw [if_pos (sym v b l)]
        omega
    · omega
  have h := sum_le_sum (s := univ) (fun v _ => le v)
  rw [total, sum_add_distrib] at h
  have := quota a
  have := quota b
  omega

/-- Count one representative per isolated class or matched pair. -/
theorem divisor (side : K → Bool) (size : K → ℕ) (link : K → K → Prop) (m : ℕ)
    (sym : ∀ a b, link a b → link b a)
    (opp : ∀ a b, link a b → side a ≠ side b)
    (total : ∑ v, size v = 4*m)
    (quota : ∀ a, size a + (∑ v, if link a v then size v else 0) = m-1)
    (single : ∀ u a b, link u a → link u b → a = b) :
    m-1 ∣ 4*m := by
  let rep (u : K) := side u = true ∨ ¬∃ v, link u v
  let term (u v : K) : ℕ := if rep u ∧ link u v then size v else 0
  have col (v : K) : (if rep v then size v else 0) + ∑ u, term u v = size v := by
    by_cases hv : rep v
    · have z (u : K) : term u v = 0 := by
        have no : ¬(rep u ∧ link u v) := by
          rintro ⟨hu,h⟩
          have eu := hu.resolve_right (not_not.mpr ⟨v,h⟩)
          have ev := hv.resolve_right (not_not.mpr ⟨u,sym u v h⟩)
          exact opp u v h (eu.trans ev.symm)
        exact if_neg no
      simp [hv, z]
    · obtain ⟨u,h⟩ : ∃ u, link v u := by
        by_contra nx
        exact hv (.inr nx)
      have hu : rep u := by
        left
        have f : side v ≠ true := fun e => hv (.inl e)
        have n := opp v u h
        revert f n
        cases side v <;> cases side u <;> simp
      rw [if_neg hv, zero_add, sum_eq_single_of_mem u (mem_univ u)]
      · exact if_pos ⟨hu,sym v u h⟩
      · intro b _ ne
        exact if_neg fun hb => ne (single v b u (sym b v hb.2) h)
  have row (u : K) : (if rep u then size u else 0) + ∑ v, term u v =
      if rep u then m-1 else 0 := by
    by_cases hu : rep u
    · simpa only [term, hu, true_and, if_true] using quota u
    · simp [hu,term]
  rw [← total, ← sum_congr rfl (fun v _ => col v), sum_add_distrib,
    sum_comm (f := fun v u => term u v), ← sum_add_distrib]
  apply dvd_sum
  intro i _
  rw [row]
  split <;> simp

#print axioms flip
#print axioms cover
#print axioms matching
#print axioms divisor
end SmallCuts
