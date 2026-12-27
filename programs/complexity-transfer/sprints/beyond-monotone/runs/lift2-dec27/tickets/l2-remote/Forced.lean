import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators

/- A witness consists of one shared slope per edge and a right side per
   vertex. 'enabled u a' says the star of address assignment a is allowed
   at u. No uniqueness of a witnessing table is assumed. -/
namespace Remote

abbrev Bit := ZMod 2

variable {V E : Type} [DecidableEq V] [Fintype E]
variable (left right : E → V)

def lhs (s a : E → Bit) (u : V) : Bit :=
  ∑ e, ((if left e = u then s e * a e else 0) +
        (if right e = u then s e * a e else 0))

def sealed (s : E → Bit) (S : Finset V) : Prop :=
  ∀ e, s e ≠ 0 → (left e ∈ S ↔ right e ∈ S)

theorem cancel (s a : E → Bit) (S : Finset V) (h : sealed left right s S) :
    ∑ u ∈ S, lhs left right s a u = 0 := by
  unfold lhs
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero ?_
  intro e _
  rw [Finset.sum_add_distrib]
  by_cases hn : s e = 0
  · simp [hn]
  by_cases hl : left e ∈ S
  · have hr := (h e hn).mp hl
    have two : (2 : Bit) = 0 := by decide
    simp [Finset.sum_ite_eq, hl, hr, ← two_mul, two]
  · have hr : right e ∉ S := mt (h e hn).mpr hl
    simp [Finset.sum_ite_eq, hl, hr]

variable (enabled : V → (E → Bit) → Prop) (s : E → Bit) (r : V → Bit)

def covers : Prop := ∀ u a, enabled u a → lhs left right s a u = r u

theorem forced (hc : covers left right enabled s r)
    (S : Finset V) (hS : sealed left right s S) (odd : ∑ u ∈ S, r u = 1)
    (p : V) (a : E → Bit) (ha : ∀ u, u ≠ p → enabled u a) : p ∈ S := by
  by_contra hp
  have zero : ∑ u ∈ S, r u = 0 := by
    refine Eq.trans (Finset.sum_congr rfl ?_) (cancel left right s a S hS)
    intro u hu
    exact (hc u a (ha u (by intro eq; exact hp (eq ▸ hu)))).symm
  exact one_ne_zero (odd.symm.trans zero)

theorem all_sites (hc : covers left right enabled s r)
    (S : Finset V) (hS : sealed left right s S) (odd : ∑ u ∈ S, r u = 1)
    (path : Finset V)
    (switch : ∀ p ∈ path, ∃ a, ∀ u, u ≠ p → enabled u a) :
    path ⊆ S := by
  intro p hp
  obtain ⟨a, ha⟩ := switch p hp
  exact forced left right enabled s r hc S hS odd p a ha

theorem forced_edge [Fintype V] (hc : covers left right enabled s r)
    (odd : ∑ u, r u = 1) (p q : V) (hpq : p ≠ q)
    (a b : E → Bit) (ha : ∀ u, u ≠ p → enabled u a) (hb : ∀ u, u ≠ q → enabled u b)
    (edge : E) (same : ∀ e, e ≠ edge → a e = b e) : s edge ≠ 0 := by
  intro h0
  have zero : ∑ u, r u = 0 := by
    refine Eq.trans (Finset.sum_congr rfl ?_)
      (cancel left right s a Finset.univ (by intro e _; simp))
    intro u _
    by_cases hu : u = p
    · rw [hu, ← hc p b (hb p hpq)]
      unfold lhs
      apply Finset.sum_congr rfl
      intro e _
      by_cases he : e = edge
      · simp [he, h0]
      · rw [same e he]
    · exact (hc u a (ha u hu)).symm
  exact one_ne_zero (odd.symm.trans zero)

#print axioms cancel
#print axioms forced
#print axioms all_sites
#print axioms forced_edge

end Remote
