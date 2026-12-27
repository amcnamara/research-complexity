import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card

/-!
An undirected edge has two darts, also for a loop. A non-backtracking walk
between old vertices increases edges minus vertices when at least one edge is
new. The other edges can be shared arbitrarily with previous walks.
-/

namespace SwitchGraph
open Finset

variable {E V : Type*} [DecidableEq E] [DecidableEq V]

def rev (d : E × Bool) : E × Bool := (d.1, !d.2)

def freshEdges (old : Finset E) (d : ℕ → E × Bool) (k : ℕ) : Finset E :=
  ((range k).image fun i => (d i).1) \ old

def freshVertices (old : Finset V) (v : ℕ → V) (k : ℕ) : Finset V :=
  ((range (k+1)).image v) \ old

omit [DecidableEq E] in
/-- Every new vertex has two distinct outgoing darts of new edges. There
is also a dart of a new edge based outside the set of new vertices. -/
theorem incidence (tail : E × Bool → V) (B : Finset E) (W : Finset V)
    (inside : ∀ w ∈ W, ∃ x y, x.1 ∈ B ∧ y.1 ∈ B ∧ x ≠ y ∧ tail x = w ∧ tail y = w)
    (boundary : ∃ x, x.1 ∈ B ∧ tail x ∉ W) :
    W.card + 1 ≤ B.card := by
  let D : Finset (E × Bool) := B ×ˢ univ
  have mem (x : E × Bool) (h : x.1 ∈ B) : x ∈ D :=
    mem_product.mpr ⟨h, mem_univ _⟩
  have hsum : ∑ _w ∈ W, 2 ≤ ∑ w ∈ W, (D.filter fun x => tail x = w).card := by
    apply sum_le_sum
    intro w hw
    obtain ⟨x,y,hx,hy,hne,hxt,hyt⟩ := inside w hw
    exact one_lt_card.mpr ⟨x, mem_filter.mpr ⟨mem x hx, hxt⟩,
      y, mem_filter.mpr ⟨mem y hy, hyt⟩, hne⟩
  rw [sum_card_fiberwise_eq_card_filter, sum_const] at hsum
  change W.card * 2 ≤ _ at hsum
  have lt : (D.filter fun x => tail x ∈ W).card < D.card := by
    obtain ⟨x,hx,ho⟩ := boundary
    refine card_lt_card ⟨filter_subset _ _, ?_⟩
    intro sub
    exact ho (mem_filter.mp (sub (mem x hx))).2
  have hD : D.card = B.card * 2 := by simp [D]
  omega

/-- The walk uses darts numbered 0 through k-1, visiting vertices 0 through k.
An edge already present has both endpoints present. Endpoints can coincide. -/
theorem freshGain (tail : E × Bool → V) (oldE : Finset E) (oldV : Finset V)
    (closed : ∀ d, d.1 ∈ oldE → tail d ∈ oldV)
    (d : ℕ → E × Bool) (v : ℕ → V) (k : ℕ)
    (first : v 0 ∈ oldV) (last : v k ∈ oldV)
    (src : ∀ i < k, tail (d i) = v i)
    (dst : ∀ i < k, tail (rev (d i)) = v (i+1))
    (nb : ∀ i, i+1 < k → rev (d i) ≠ d (i+1))
    (fresh : ∃ i, i < k ∧ (d i).1 ∉ oldE) :
    (freshVertices oldV v k).card + 1 ≤ (freshEdges oldE d k).card := by
  have hf (i : ℕ) (hi : i < k) (hn : (d i).1 ∉ oldE) :
      (d i).1 ∈ freshEdges oldE d k :=
    mem_sdiff.mpr ⟨mem_image.mpr ⟨i, mem_range.mpr hi, rfl⟩, hn⟩
  apply incidence tail
  · intro w hw
    obtain ⟨hv, hn⟩ := mem_sdiff.mp hw
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hv
    have hik := mem_range.mp hi
    cases i with
    | zero => exact (hn first).elim
    | succ j =>
      have hlt : j+1 < k := by
        have hne : j+1 ≠ k := by intro h; rw [h] at hn; exact hn last
        omega
      have hj : j < k := by omega
      have l := dst j hj
      have r := src (j+1) hlt
      refine ⟨rev (d j), d (j+1), hf j hj ?_, hf (j+1) hlt ?_, nb j hlt, l, r⟩
      · intro old
        exact hn (l ▸ closed (rev (d j)) old)
      · intro old
        exact hn (r ▸ closed (d (j+1)) old)
  · let i := Nat.find fresh
    have hi : i < k ∧ (d i).1 ∉ oldE := Nat.find_spec fresh
    have start : v i ∈ oldV := by
      cases heq : i with
      | zero => exact first
      | succ j =>
        have hj : j < k := by omega
        have old : (d j).1 ∈ oldE := by
          by_contra hn
          have hmin : i ≤ j := Nat.find_min' fresh ⟨hj, hn⟩
          omega
        exact dst j hj ▸ closed (rev (d j)) old
    refine ⟨d i, hf i hi.1 hi.2, ?_⟩
    rw [src i hi.1]
    exact fun hm => (mem_sdiff.mp hm).2 start

#print axioms incidence
#print axioms freshGain
end SwitchGraph
