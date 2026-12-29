import Mathlib.Tactic

/-! Prefix coverage. The group argument uses subtraction so it also works
outside characteristic two. Circuit semantics and sampling are separate. -/
namespace LiftThree.PrefixCoverage

section Named
variable {X Y Z W : Type*} [AddCommGroup X] [AddCommGroup Y]
  [AddCommGroup Z] [AddCommGroup W]

/-- Terms can repeat and the target sum need not itself have a name. -/
theorem prescribedSum (F : X →+ Y) (x : X) (a : Y) (l : List Y)
    (eqn : F x = a + l.sum) (hits : ∀ b ∈ l, b ∈ Set.range F) :
    ∃ y : X, ∃ terms : List X, F y = a ∧ terms.map F = l ∧ y + terms.sum = x := by
  have lifts (s : List Y) (h : ∀ b ∈ s, b ∈ Set.range F) :
      ∃ t : List X, t.map F = s := by
    induction s with
    | nil => exact ⟨[], rfl⟩
    | cons b s ih =>
      obtain ⟨z, hz⟩ := h b (by simp)
      obtain ⟨t, ht⟩ := ih (fun c hc => h c (List.mem_cons_of_mem _ hc))
      exact ⟨z :: t, by simp [hz, ht]⟩
  obtain ⟨t, ht⟩ := lifts l hits
  refine ⟨x - t.sum, t, ?_, ht, sub_add_cancel _ _⟩
  rw [map_sub, map_list_sum, ht, eqn, add_sub_cancel_right]

/-- A shared label prefix only leaves collisions on a smaller kernel. -/
theorem sharedPrefix (F : X →+ Y) (head : X →+ Z) (tail : X →+ W)
    (sep : ∀ v, F v = 0 → head v = 0 → tail v = 0 → v = 0)
    {x y : X} (eqn : F x = F y) (hh : head x = head y)
    (ht : tail x = tail y) : x = y := by
  apply sub_eq_zero.mp
  apply sep
  · rw [map_sub, eqn, sub_self]
  · rw [map_sub, hh, sub_self]
  · rw [map_sub, ht, sub_self]

end Named

section Routing
variable {K H B : Type*}

/-- Different lists may require different good old label maps.
Intersect before taking a union. The data can be individual flags. -/
theorem oneGoodPerList (route : K → H → Set B) (truth : Set B)
    (good : ∀ k, ∃ l, route k l ⊆ truth) :
    (⋃ k, ⋂ l, route k l) ⊆ truth := by
  intro b hb
  obtain ⟨k, hk⟩ := Set.mem_iUnion.mp hb
  obtain ⟨l, hl⟩ := good k
  exact hl (Set.mem_iInter.mp hk l)

/-- One source can depend on the witness. It must work for all maps. -/
theorem keepAllMaps (route : K → H → Set B) (truth : Set B)
    (keep : ∀ b ∈ truth, ∃ k, ∀ l, b ∈ route k l) :
    truth ⊆ (⋃ k, ⋂ l, route k l) := by
  intro b hb
  obtain ⟨k, hk⟩ := keep b hb
  exact Set.mem_iUnion.mpr ⟨k, Set.mem_iInter.mpr hk⟩

/-- Union first would need a stronger assertion. -/
theorem swappedFails :
    (∀ k : Bool, ∃ l : Bool, k ≠ l) ∧ (∀ l : Bool, ∃ k : Bool, k = l) := by
  decide

/-- Missing common coverage for the actual tuple loses the entire chain. -/
theorem missingTerm {R : Type*} (image : K → Set R) (needed : Set R)
    (no : ∀ k, ∃ r ∈ needed, r ∉ image k)
    (presence : K → H → Set R) (bounded : ∀ k l, presence k l ⊆ image k) :
    ¬ ∃ k l, needed ⊆ presence k l := by
  rintro ⟨k, l, cover⟩
  obtain ⟨r, hr, miss⟩ := no k
  exact miss (bounded k l (cover hr))

/-- Independent block tests on joined flags can use different witnesses. -/
theorem mixedBlocks {X J : Type*} (record : X → Set B) (row : Set B)
    (accept : J → Set B → Prop)
    (positive : ∀ j u v, u ⊆ v → accept j u → accept j v)
    (hits : ∀ j, ∃ x, record x ⊆ row ∧ accept j (record x)) :
    ∀ j, accept j row := by
  intro j
  obtain ⟨x, hx, ok⟩ := hits j
  exact positive j _ _ hx ok
end Routing

/-- A full-support collision first seen at the last position and
detected in equation M+1 can evade just one live final count. -/
theorem onlyAnchor (M a w y g : ℕ) (top : y = M + g - 1)
    (live : M ≤ a) (pre : w ≤ a) (suf : a - w ≤ 0)
    (miss : w ≤ M) : a = M ∧ w = M ∧ y = a + g - 1 := by
  omega

/-- Project the *augmented* rectangle. The same surplus of weight
bounds both the count error and the possible extra nullity. -/
theorem singleSurplus (w s h d r R ρ : ℕ)
    (slack : s ≤ w + h)
    (nul : s ≤ R + h + d)
    (rect : min w (R + d) ≤ ρ + r) :
    s + d ≤ ρ + h + d + r := by
  omega

/-- Exact counts give an onto test using the real rectangle alone. -/
theorem exactDeficit (w R ρ H r : ℕ) (nul : w ≤ R + H)
    (rect : min w R ≤ ρ + r) : w ≤ ρ + H + r := by
  omega

/-- At the true rank guess the appended target equations have slack. -/
theorem fittingRows (a q h : ℕ) (hq : q ≤ a) :
    let d := a - q
    let l := a - q - h
    (l = 0 ∨ l + h ≤ d) ∧ d - l ≤ h := by
  dsimp
  omega

/-- For any rank guess that could pass the complement guard. -/
theorem guardBudget (a y R r q h : ℕ)
    (ay : a ≤ y) (rR : r ≤ R) (qR : q ≤ R)
    (mayPass : R - r < R - q + h + h) :
    y - r ≤ (a - q - h) + (y - a) + 3 * h := by
  omega

theorem guardWitness (R r q h : ℕ) (lo : R - q + h + h ≤ R - r) :
    let j := R - r - h
    R - q + h ≤ j ∧ R - r - j = h := by
  dsimp
  omega

end LiftThree.PrefixCoverage

open LiftThree.PrefixCoverage
#print axioms prescribedSum
#print axioms sharedPrefix
#print axioms oneGoodPerList
#print axioms keepAllMaps
#print axioms swappedFails
#print axioms missingTerm
#print axioms mixedBlocks
#print axioms onlyAnchor
#print axioms singleSurplus
#print axioms exactDeficit
#print axioms fittingRows
#print axioms guardBudget
#print axioms guardWitness
