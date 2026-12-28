import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

namespace OldQuestions
open Finset

-- A side is a set of labels. If there are fewer sides than labels,
-- some label can be covered by one other witness for every incident side.
theorem cover (X C : Finset ℕ) (P : ℕ → Finset ℕ) (small : C.card < X.card)
    (inside : ∀ c ∈ C, P c ⊆ X) :
    ∃ z ∈ X, ∃ D ⊆ X, z ∉ D ∧ D.card ≤ (C.filter fun c => z ∈ P c).card ∧
      ∀ c ∈ C, z ∈ P c → (P c ∩ D).Nonempty := by
  let lone := fun c => if (P c).card ≤ 1 then P c else ∅
  have tooFew : (C.biUnion lone).card < X.card := by
    calc
      _ ≤ ∑ c ∈ C, (lone c).card := card_biUnion_le
      _ ≤ ∑ _c ∈ C, 1 := by
        apply sum_le_sum
        intro c _
        unfold lone
        split
        · assumption
        · simp
      _ = C.card := by simp
      _ < _ := small
  have omitted : ∃ z ∈ X, z ∉ C.biUnion lone := by
    by_contra! all
    have sub : X ⊆ C.biUnion lone := fun z hz => all z hz
    exact (not_lt_of_ge (card_le_card sub)) tooFew
  obtain ⟨z,hz,unmarked⟩ := omitted
  let J := C.filter (fun c => z ∈ P c)
  have pick (c) (hc : c ∈ J) : ∃ i ∈ P c, i ≠ z := by
    obtain ⟨mem,hit⟩ := mem_filter.mp hc
    have big : ¬(P c).card ≤ 1 := by
      intro sm
      have a : z ∈ lone c := by simpa [lone, sm] using hit
      exact unmarked (mem_biUnion.mpr ⟨c,mem,a⟩)
    by_contra! only
    have sub : P c ⊆ {z} := fun i hi => mem_singleton.mpr (only i hi)
    exact big ((card_le_card sub).trans (by simp))
  choose! f hf using pick
  refine ⟨z,hz,J.image f,?_,?_,card_image_le,?_⟩
  · intro i hi
    obtain ⟨c,hc,rfl⟩ := mem_image.mp hi
    exact inside c (mem_filter.mp hc).1 (hf c hc).1
  · intro bad
    obtain ⟨c,hc,eq⟩ := mem_image.mp bad
    exact (hf c hc).2 eq
  · intro c hc hit
    have inJ : c ∈ J := mem_filter.mpr ⟨hc,hit⟩
    exact ⟨f c,mem_inter.mpr ⟨(hf c inJ).1,mem_image_of_mem f inJ⟩⟩

-- Grid step bound for independent tails is an input. At the first
-- crossing the probability lies between 3/8 and 13/32.
theorem tune (Q d : ℕ) (F : ℕ → ℕ) (pos : 0 < d)
    (start : F 0 = 0) (last : F Q = d)
    (jump : ∀ i < Q, 32*F (i+1) ≤ 32*F i + d) :
    ∃ j ≤ Q, 3*d ≤ 8*F j ∧ 32*F j ≤ 13*d := by
  let M := (range (Q+1)).filter (fun i => 3*d ≤ 8*F i)
  have hn : M.Nonempty := ⟨Q,mem_filter.mpr ⟨mem_range.mpr (by omega),by omega⟩⟩
  let j := M.min' hn
  obtain ⟨h1,h2⟩ := mem_filter.mp (M.min'_mem hn)
  have le : j ≤ Q := Nat.lt_succ_iff.mp (mem_range.mp h1)
  change 3*d ≤ 8*F j at h2
  have nz : j ≠ 0 := by intro z; rw [z,start] at h2; omega
  have before : 8*F (j-1) < 3*d := by
    by_contra! h
    have h0 : j-1 ∈ M := mem_filter.mpr ⟨mem_range.mpr (by omega),h⟩
    have : j ≤ j-1 := M.min'_le _ h0
    omega
  have step := jump (j-1) (by omega)
  rw [Nat.sub_add_cancel (by omega)] at step
  exact ⟨j,le,h2,by omega⟩

-- On one common sequence of observation indices, passing a threshold
-- count is increasing in the allowed prefix integer.
theorem ordered (I : Finset ℕ) (r : ℕ → ℕ) (k x y : ℕ) (le : x ≤ y)
    (pass : k ≤ (I.filter fun t => r t < x).card) :
    k ≤ (I.filter fun t => r t < y).card := by
  refine pass.trans (card_le_card ?_)
  intro i hi
  obtain ⟨mem,lt⟩ := mem_filter.mp hi
  exact mem_filter.mpr ⟨mem,lt.trans_le le⟩

-- The same positive pair may use different observation indices for
-- its two members. A passing event depends on one maximum of minima.
theorem collapse (C : Finset (ℕ × ℕ)) (a : ℕ → ℕ)
    (pass : ℕ → Prop) (zero : ¬pass 0) (inc : ∀ x y, x ≤ y → pass x → pass y) :
    (∃ e ∈ C, pass (a e.1) ∧ pass (a e.2)) ↔
      pass (C.sup fun e => min (a e.1) (a e.2)) := by
  let f := fun e : ℕ × ℕ => min (a e.1) (a e.2)
  constructor
  · rintro ⟨e,he,left,right⟩
    refine inc (f e) (C.sup f) (le_sup he) ?_
    unfold f
    rcases le_total (a e.1) (a e.2) with h | h
    · rwa [min_eq_left h]
    · rwa [min_eq_right h]
  · intro h
    rcases C.eq_empty_or_nonempty with eq | hn
    · subst C
      exact False.elim (zero (by simpa using h))
    · obtain ⟨e,he,top⟩ := exists_mem_eq_sup C hn f
      have best : pass (f e) := by rw [← top]; exact h
      exact ⟨e,he,inc _ _ (min_le_left _ _) best,inc _ _ (min_le_right _ _) best⟩

-- After multiplying by one denominator d, adding the center cannot
-- increase a map probability past both its old value and 13/32.
theorem aggregate (G : Finset ℕ) (d : ℕ) (u v : ℕ → ℕ)
    (step : ∀ g ∈ G, u g ≤ v g ∧ v g ≤ d ∧ (v g = u g ∨ 32*v g ≤ 13*d)) :
    (∑ g ∈ G, u g) ≤ ∑ g ∈ G, v g ∧
      32*(∑ g ∈ G, v g) ≤ 13*(G.card*d) + 19*(∑ g ∈ G, u g) := by
  constructor
  · exact sum_le_sum (fun g hg => (step g hg).1)
  · have each (g) (hg : g ∈ G) : 32*v g ≤ 13*d + 19*u g := by
      obtain ⟨_,cap,alt⟩ := step g hg
      omega
    have total := sum_le_sum each
    rw [← mul_sum, sum_add_distrib, sum_const_nat (fun _ _ => rfl), ← mul_sum] at total
    linarith

-- u, v are the independent probabilities times d, x and y the actual
-- probabilities with the same scaling. These strict inequalities allow
-- either source to receive the specified common answer.
theorem common (u v x y d : ℕ) (pos : 0 < d) (inc : u ≤ v)
    (cost : 32*v ≤ 13*d+19*u)
    (a : 48*x ≤ 48*u+d) (b : 48*u ≤ 48*x+d)
    (c : 48*y ≤ 48*v+d) (e : 48*v ≤ 48*y+d) :
    (8*u ≤ 3*d → 3*x < 2*d ∧ 3*y < 2*d) ∧
    (3*d < 8*u → d < 3*x ∧ d < 3*y) := by
  omega

#print axioms cover
#print axioms tune
#print axioms ordered
#print axioms collapse
#print axioms aggregate
#print axioms common
end OldQuestions
