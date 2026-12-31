import Mathlib.Data.List.Chain
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases

namespace OddFlags

/-- Twice the neighborhood score. The two cases describe the smaller
product face and the new pyramid vertices respectively. -/
theorem neighborhood (a t : ℤ) (bit : a = 0 ∨ a = 1) (ht : 0 ≤ t) :
    let f := 2*a*(t-1) - t*(t-1)
    f ≤ 0 ∧ (f = 0 ↔ (a = 0 ∧ t ≤ 1) ∨ (a = 1 ∧ (t = 1 ∨ t = 2))) := by
  by_cases h : t ≤ 2
  · interval_cases t <;> rcases bit with rfl | rfl <;> norm_num
  have h1 : 0 < t-1 := by omega
  have h2 : 0 < t-2 := by omega
  rcases bit with rfl | rfl
  · have hn : 2*0*(t-1) - t*(t-1) < 0 := by nlinarith [mul_pos (show 0 < t by omega) h1]
    exact ⟨hn.le, iff_of_false hn.ne (by omega)⟩
  · have hn : 2*1*(t-1) - t*(t-1) < 0 := by nlinarith [mul_pos h1 h2]
    exact ⟨hn.le, iff_of_false hn.ne (by omega)⟩

/-- Varying at the child requires the same two labels if a parent's
first gate remains the first. Earlier gates are retained in the test. -/
def varies {V : Type*} (r : V → Prop) : Prop :=
  ∃ x y, r x ∧ r y ∧ x ≠ y

theorem strictly_later {V : Type*} [AddCommGroup V]
    (p c : ℕ → V → Prop) (i j : ℕ) (a b : V) (W : V → Prop)
    (first : ∀ t < i, ¬varies (p t)) (refines : ∀ t x, c t x → p t x)
    (two : ∀ x, p i x → x = a ∨ x = b)
    (diff : ∀ x y, c i x → c i y → W (x-y)) (miss : ¬W (a-b))
    (later : varies (c j)) : i < j := by
  by_contra! h
  obtain ⟨x,y,hx,hy,ne⟩ := later
  rcases h.lt_or_eq with lt | rfl
  · exact first j lt ⟨x,y,refines _ _ hx,refines _ _ hy,ne⟩
  · rcases two x (refines _ _ hx) with rfl | rfl <;>
      rcases two y (refines _ _ hy) with eq | eq <;>
      first | exact ne eq.symm | subst y; exact miss (diff _ _ hx hy)
            | subst y; exact miss (diff _ _ hy hx)

/-- One missing direction at each level yields a coherent chain.
The list is ordered by the successive physical indices. -/
theorem descent {S : Type*} (level mark : S → ℕ) (step : S → S → Prop)
    (next : ∀ s, 1 < level s →
       ∃ t, step s t ∧ level s = level t + 1 ∧ mark s < mark t)
    (s : S) (pos : 0 < level s) :
    ∃ tail : List S, (s :: tail).length = level s ∧
        List.Chain step s tail ∧
        (s :: tail).Pairwise (fun a b => mark a < mark b) := by
  induction s using (measure level).wf.induction with
  | h s ih =>
    by_cases more : 1 < level s
    · obtain ⟨t,st,l,lt⟩ := next s more
      obtain ⟨ts,len,ch,pa⟩ := ih t (show level t < level s by omega) (by omega)
      refine ⟨t :: ts, ?_, List.chain_cons.mpr ⟨st,ch⟩, ?_⟩
      · rw [List.length_cons, len, l]
      · refine List.pairwise_cons.mpr ⟨?_,pa⟩
        intro z hz
        rcases List.mem_cons.mp hz with rfl | h
        · exact lt
        · exact lt.trans ((List.pairwise_cons.mp pa).1 _ h)
    · have eq : level s = 1 := by omega
      exact ⟨[], by simp [eq], by simp, by simp⟩

#print axioms neighborhood
#print axioms strictly_later
#print axioms descent
end OddFlags
