import Balance

/-! The balancing move now has to leave the entire high subgraph fixed.
Balance.lean is the pinned sim-rank-induced file named in checks.md. -/
namespace Filtered

open Finset Induced
variable {V : Type} [DecidableEq V]

/-- Outside low, preserve degrees and the full induced graph. -/
def frozen (low : Finset V) (G F : V → Finset V) : Prop :=
  ∀ i ∉ low, (F i).card = (G i).card ∧ ∀ j ∉ low, (j ∈ F i ↔ j ∈ G i)

theorem protect {G : V → Finset V} (g : Simple G) {low : Finset V} {u v w : V}
    (hu : u ∈ low) (hv : v ∈ low) (yes : w ∈ G u) (no : w ∉ G v) :
    frozen low G (move G u v w) := by
  intro i hi
  have iu : i ≠ u := by rintro rfl; contradiction
  have iv : i ≠ v := by rintro rfl; contradiction
  by_cases a : i = w
  · subst i
    have avoid : v ∉ (G w).erase u := fun h => no ((g.2 w v).mp (mem_of_mem_erase h))
    simp only [move, if_neg iu, if_neg iv, if_true, card_insert_of_not_mem avoid]
    refine ⟨card_erase_add_one ((g.2 u w).mp yes), ?_⟩
    intro j hj
    have ju : j ≠ u := by rintro rfl; contradiction
    have jv : j ≠ v := by rintro rfl; contradiction
    simp [ju, jv]
  simp [move, iu, iv, a]

variable [Fintype V]

theorem low_sum {low : Finset V} {G F : V → Finset V}
    (same : frozen low G F) (total : (∑ i, (F i).card) = (∑ i, (G i).card)) :
    (∑ i ∈ low, (F i).card) = ∑ i ∈ low, (G i).card := by
  have outside : (∑ i ∈ lowᶜ, (F i).card) = ∑ i ∈ lowᶜ, (G i).card :=
    sum_congr rfl fun i hi => (same i (mem_compl.mp hi)).1
  rw [← sum_add_sum_compl low, ← sum_add_sum_compl low (fun i => (G i).card),
    outside] at total
  omega

/-- Local form of the degree cap. The potential counts global excess,
but only low vertices ever donate or receive a unit of degree. -/
theorem cap_low (G : V → Finset V) (g : Simple G) (low : Finset V) (B : ℕ)
    (avg : (∑ i ∈ low, (G i).card) ≤ low.card * B) :
    ∃ F : V → Finset V, Simple F ∧ (∑ i, (F i).card) = (∑ i, (G i).card) ∧
      frozen low G F ∧ ∀ i ∈ low, (F i).card ≤ B := by
  classical
  let ok (k : ℕ) := ∃ F : V → Finset V, Simple F ∧
    (∑ i, (F i).card) = (∑ i, (G i).card) ∧ frozen low G F ∧
      (∑ i, ((F i).card - B)) = k
  have existsOk : ∃ k, ok k :=
    ⟨_, G, g, rfl, fun _ _ => ⟨rfl, fun _ _ => Iff.rfl⟩, rfl⟩
  obtain ⟨F, h, size, fixed, best⟩ := Nat.find_spec existsOk
  refine ⟨F, h, size, fixed, ?_⟩
  intro u hu
  by_contra! high
  have other : ∃ v ∈ low, (F v).card < B := by
    by_contra! allHigh
    have bad : (∑ _i ∈ low, B) < ∑ i ∈ low, (F i).card :=
      sum_lt_sum allHigh ⟨u, hu, high⟩
    rw [sum_const_nat (fun _ _ => rfl), low_sum fixed size] at bad
    exact (not_lt_of_ge avg) bad
  obtain ⟨v, hv, lt⟩ := other
  have uv : u ≠ v := by rintro rfl; omega
  obtain ⟨w, wu, wv, yes, no⟩ := donor h (u := u) (v := v) (by omega)
  have guard := protect h hu hv yes no
  have inv : frozen low G (move F u v w) := by
    intro i hi
    exact ⟨(guard i hi).1.trans (fixed i hi).1,
      fun j hj => (guard i hi).2 j hj |>.trans ((fixed i hi).2 j hj)⟩
  have eq := sums h uv wu wv yes no (fun n => n)
  have dec := sums h uv wu wv yes no (fun n => n-B)
  have le : Nat.find existsOk ≤ ∑ i, ((move F u v w i).card - B) :=
    Nat.find_min' existsOk ⟨move F u v w, move_simple h uv wu wv, by omega, inv, rfl⟩
  omega

/-- Double count the edges in each tail of the minimum of the
two prescribed target degrees. These need not be the internal degrees. -/
def tail (G : V → Finset V) (deg : V → ℕ) (t : ℕ) : ℕ :=
  ∑ i, ((G i).filter (fun j => t ≤ min (deg i) (deg j))).card

theorem tails {G F : V → Finset V} {low : Finset V} (deg : V → ℕ) (D : ℕ)
    (floor : ∀ i, D ≤ deg i) (light : ∀ i ∈ low, deg i = D)
    (fixed : frozen low G F) (same : (∑ i, (F i).card) = (∑ i, (G i).card))
    (t : ℕ) : tail F deg t = tail G deg t := by
  unfold tail
  by_cases h : t ≤ D
  · have all : ∀ i j, t ≤ min (deg i) (deg j) := by
      intro i j
      exact le_min (h.trans (floor i)) (h.trans (floor j))
    simpa [all] using same
  refine sum_congr rfl ?_
  intro i _
  apply congrArg Finset.card
  ext j
  simp only [mem_filter, le_min_iff]
  by_cases x : i ∈ low
  · simp [light i x, h]
  by_cases y : j ∈ low
  · simp [light j y, h]
  rw [(fixed i x).2 j y]

#print axioms protect
#print axioms low_sum
#print axioms cap_low
#print axioms tails

end Filtered
