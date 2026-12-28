import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace DrawCollision
open Finset
variable {I J : Type} [DecidableEq I]

/-- Each comparison sees at most two variables. Each variable occurs at
    most w times. A comparison with no variables is handled separately. -/
theorem pack [DecidableEq J] (s : Finset J) (v : J → Finset I) (w k : ℕ)
    (size : ∀ j ∈ s, (v j).Nonempty ∧ (v j).card ≤ 2)
    (freq : ∀ i, #{j ∈ s | i ∈ v j} ≤ w)
    (many : k * (2*w) ≤ s.card) (pos : 0 < w) :
    ∃ t ⊆ s, t.card = k ∧ ∀ j ∈ t, ∀ l ∈ t, j ≠ l → Disjoint (v j) (v l) := by
  induction k generalizing s with
  | zero => exact ⟨∅, empty_subset _, rfl, by simp⟩
  | succ k rec =>
    rw [Nat.succ_mul] at many
    obtain ⟨j,hj⟩ : s.Nonempty := card_pos.mp (by omega)
    let touch := fun i => s.filter fun l => i ∈ v l
    let removed := (v j).biUnion touch
    have bound : removed.card ≤ 2*w := by
      refine card_biUnion_le.trans ?_
      calc
        _ ≤ ∑ _ ∈ v j, w := sum_le_sum fun i _ => freq i
        _ = (v j).card * w := by simp
        _ ≤ 2*w := Nat.mul_le_mul_right w (size j hj).2
    have lt : k*(2*w) ≤ (s \ removed).card :=
      le_trans (by omega) (le_card_sdiff removed s)
    have freq' : ∀ i, #{l ∈ s \ removed | i ∈ v l} ≤ w := by
      intro i
      exact (card_le_card (filter_subset_filter _ sdiff_subset)).trans (freq i)
    obtain ⟨t,sub,card,dis⟩ := rec (s \ removed)
      (fun l hl => size _ (mem_sdiff.mp hl).1) freq' lt
    have apart : ∀ l ∈ t, Disjoint (v j) (v l) := by
      intro l hl
      obtain ⟨hs,hn⟩ := mem_sdiff.mp (sub hl)
      exact disjoint_left.mpr fun i hi hi' =>
        hn (mem_biUnion.mpr ⟨i,hi,mem_filter.mpr ⟨hs,hi'⟩⟩)
    have no : j ∉ t := by
      intro h
      obtain ⟨i,hi⟩ := (size j hj).1
      exact disjoint_left.mp (apart j h) hi hi
    refine ⟨insert j t, insert_subset hj (sub.trans sdiff_subset),
      by simp [no, card], ?_⟩
    intro a ha b hb h
    rcases mem_insert.mp ha with ea|hta
    · subst a
      exact apart b (mem_of_mem_insert_of_ne hb h.symm)
    rcases mem_insert.mp hb with eb|htb
    · subst b
      exact (apart a hta).symm
    exact dis a hta b htb h

/-- For each disjoint test, one pivot is forced on all agreeing comparison
    words once the remaining variables of that test are known. -/
theorem agree [Fintype I] (t : Finset J) (v : J → Finset I) (pick : J → I)
    (mem : ∀ j ∈ t, pick j ∈ v j)
    (apart : ∀ j ∈ t, ∀ l ∈ t, j ≠ l → Disjoint (v j) (v l))
    (words : Finset (I → Bool))
    (force : ∀ j ∈ t, ∀ x ∈ words, ∀ y ∈ words,
      (∀ i ∈ v j, i ≠ pick j → x i = y i) → x (pick j) = y (pick j)) :
    words.card ≤ 2 ^ (Fintype.card I - t.card) := by
  classical
  let pivots := t.image pick
  have unique : Set.InjOn pick t := by
    intro j hj l hl eq
    by_contra h
    exact disjoint_left.mp (apart j hj l hl h) (mem j hj) (eq.symm ▸ mem l hl)
  have card : pivots.card = t.card := card_image_of_injOn unique
  let encode := fun x : ↥words => fun i : ↥(pivotsᶜ : Finset I) => x.val i.val
  have inj : Function.Injective encode := by
    intro x y h
    apply Subtype.ext
    funext i
    have ext : ∀ u ∉ pivots, x.val u = y.val u := fun u hu =>
      congrFun h ⟨u, mem_compl.mpr hu⟩
    by_cases hi : i ∈ pivots
    · obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
      apply force _ hj _ x.property _ y.property
      intro u hu ne
      apply ext
      intro hp
      obtain ⟨l,hl,rfl⟩ := mem_image.mp hp
      have diff : j ≠ l := fun he => ne (congrArg pick he.symm)
      exact disjoint_left.mp (apart j hj l hl diff) hu (mem l hl)
    · exact ext i hi
  simpa only [Fintype.card_fun, Fintype.card_coe, Fintype.card_bool,
    card_compl, card] using Fintype.card_le_of_injective encode inj

/-- Count pairs of a failing target and an auxiliary comparison compatible
    with its pins. Outside the collision event each of h menu points can
    serve at most r - 1 of them. The collision contribution costs < 1. -/
theorem anchored {X Y : Type} [Fintype X] [Fintype Y] [DecidableEq X] [DecidableEq Y]
    (targets : Y → Finset X) (bad : Finset Y) (p r h : ℕ)
    (hr : 0 < r) (hh : 0 < h)
    (pins : ∀ x, Fintype.card Y ≤ #{y | x ∈ targets y} * 2^p)
    (rare : bad.card * Fintype.card X < Fintype.card Y)
    (cap : ∀ y ∉ bad, (targets y).card ≤ h*(r-1)) :
    Fintype.card X < (h*r)*2^p := by
  have swap : (∑ x : X, #{y | x ∈ targets y}) = ∑ y, (targets y).card := by
    simp only [card_filter]
    rw [sum_comm]
    simp
  have c : ∑ y, (targets y).card < Fintype.card Y * (h*r) := by
    calc
      _ ≤ ∑ y, (h*(r-1) + if y ∈ bad then Fintype.card X else 0) := by
        apply sum_le_sum
        intro y _
        by_cases mem : y ∈ bad
        · rw [if_pos mem]
          exact (card_le_univ _).trans (Nat.le_add_left _ _)
        · simpa [mem] using cap y mem
      _ = Fintype.card Y * (h*(r-1)) + bad.card * Fintype.card X := by
        rw [sum_add_distrib, ← sum_filter]
        simp
      _ < Fintype.card Y * (h*(r-1)) + Fintype.card Y := Nat.add_lt_add_left rare _
      _ ≤ _ := by
        have h1 : h*(r-1) + 1 ≤ h*r := by
          conv => rhs; rw [← Nat.sub_add_cancel hr, Nat.mul_add, Nat.mul_one]
          exact Nat.add_le_add_left hh _
        simpa [Nat.mul_add] using Nat.mul_le_mul_left (Fintype.card Y) h1
  apply Nat.lt_of_mul_lt_mul_left (a := Fintype.card Y)
  calc
    _ = ∑ _x : X, Fintype.card Y := by simp [Nat.mul_comm]
    _ ≤ ∑ x : X, #{y | x ∈ targets y} * 2^p := sum_le_sum fun x _ => pins x
    _ = (∑ y, (targets y).card) * 2^p := by rw [← sum_mul, swap]
    _ < _ := by rw [← Nat.mul_assoc]; exact Nat.mul_lt_mul_of_pos_right c (Nat.pow_pos (by decide))

#print axioms anchored
#print axioms pack
#print axioms agree
end DrawCollision
