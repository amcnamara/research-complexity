import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/- Finite counting check for the bridge construction.
   S lists present bridges on the lower side, H absent bridges on
   the upper side. The two endpoints are disjoint a-sets. -/
namespace LossCounting
open Finset
variable {E J : Type} [DecidableEq E]

def hits (V L : Finset E) (a r : ℕ) : Finset (Finset E) :=
  (V.powersetCard a).filter fun H => r ≤ ((V \ H) ∩ L).card

/-- Any r successful marks must be avoided by the partner H. -/
theorem hitCount (V L : Finset E) (a r D : ℕ) (budget : L.card ≤ D) :
    (hits V L a r).card ≤ D.choose r * (V.card - r).choose a := by
  let R := (V ∩ L).powersetCard r
  let slots (Y : Finset E) := (V \ Y).powersetCard a
  have inside : hits V L a r ⊆ R.biUnion slots := by
    intro H h
    obtain ⟨hh, enough⟩ := mem_filter.mp h
    obtain ⟨sub, size⟩ := mem_powersetCard.mp hh
    obtain ⟨Y, hY⟩ := powersetCard_nonempty.mpr enough
    obtain ⟨hy, card⟩ := mem_powersetCard.mp hY
    refine mem_biUnion.mpr ⟨Y, mem_powersetCard.mpr ⟨?_, card⟩, mem_powersetCard.mpr ⟨?_, size⟩⟩
    · intro x hx
      obtain ⟨hv, hl⟩ := mem_inter.mp (hy hx)
      exact mem_inter.mpr ⟨(mem_sdiff.mp hv).1, hl⟩
    · intro x hx
      exact mem_sdiff.mpr ⟨sub hx, fun hxy =>
        (mem_sdiff.mp (mem_inter.mp (hy hxy)).1).2 hx⟩
  calc
    _ ≤ (R.biUnion slots).card := card_le_card inside
    _ ≤ ∑ Y ∈ R, (slots Y).card := card_biUnion_le
    _ = R.card * (V.card - r).choose a := by
      apply sum_const_nat
      intro Y hY
      obtain ⟨hy, card⟩ := mem_powersetCard.mp hY
      unfold slots
      rw [card_powersetCard, card_sdiff (Subset.trans hy inter_subset_left), card]
    _ ≤ _ := by
      unfold R
      rw [card_powersetCard]
      exact Nat.mul_le_mul_right _ (Nat.choose_le_choose _ ((card_le_card inter_subset_right).trans budget))

def pairs (F : Finset (Finset E)) (K : Finset E → Finset (Finset E)) :=
  F.biUnion fun S => (K S).image (Prod.mk S)

lemma pairs_mem (F : Finset (Finset E)) (K : Finset E → Finset (Finset E))
    (S H : Finset E) : (S,H) ∈ pairs F K ↔ S ∈ F ∧ H ∈ K S := by
  simp [pairs]

lemma pairs_card (F : Finset (Finset E)) (K : Finset E → Finset (Finset E)) :
    (pairs F K).card = ∑ S ∈ F, (K S).card := by
  unfold pairs
  rw [card_biUnion]
  · exact sum_congr rfl fun S _ => card_image_of_injective _ fun _ _ h => congrArg Prod.snd h
  · intro S _ T _ h
    refine disjoint_left.mpr ?_
    intro z hz hw
    obtain ⟨i, _, rfl⟩ := mem_image.mp hz
    obtain ⟨j, _, he⟩ := mem_image.mp hw
    exact h (congrArg Prod.fst he.symm)

def pool (U : Finset E) (a r : ℕ) (sites : Finset J) (L : J → Finset E → Finset E) :=
  sites.biUnion fun j => pairs (U.powersetCard a) (fun S => hits (U \ S) (L j S) a r)

/-- All lists for one endpoint, with no restriction on their dependence
    on that endpoint or on each other. -/
lemma pool_count (U : Finset E) (a r D : ℕ) (sites : Finset J)
    (L : J → Finset E → Finset E) (budget : ∀ j ∈ sites, ∀ S, (L j S).card ≤ D) :
    (pool U a r sites L).card ≤
      sites.card * ((U.powersetCard a).card * (D.choose r * (U.card - a - r).choose a)) := by
  let F := U.powersetCard a
  calc
    _ ≤ ∑ j ∈ sites, (pairs F fun S => hits (U \ S) (L j S) a r).card :=
      card_biUnion_le
    _ ≤ ∑ _j ∈ sites, ∑ _S ∈ F, D.choose r * (U.card - a - r).choose a := by
      apply sum_le_sum
      intro j hj
      rw [pairs_card]
      apply sum_le_sum
      intro S hS
      obtain ⟨sub, size⟩ := mem_powersetCard.mp hS
      have h := hitCount (U \ S) (L j S) a r D (budget j hj S)
      rwa [card_sdiff sub, size] at h
    _ = _ := by simp [F]

lemma in_pool (U S H : Finset E) (a r : ℕ) (sites : Finset J)
    (L : J → Finset E → Finset E) (j : J) (hj : j ∈ sites)
    (hs : S ∈ U.powersetCard a) (hh : H ∈ (U \ S).powersetCard a)
    (h : r ≤ (((U \ S) \ H) ∩ L j S).card) :
    (S,H) ∈ pool U a r sites L := by
  exact mem_biUnion.mpr ⟨j, hj, (pairs_mem _ _ S H).mpr ⟨hs, mem_filter.mpr ⟨hh, h⟩⟩⟩

theorem count (U : Finset E) (a r D : ℕ) (sites : Finset J)
    (L R : J → Finset E → Finset E)
    (ha : a ≤ U.card)
    (left : ∀ j ∈ sites, ∀ S, (L j S).card ≤ D)
    (right : ∀ j ∈ sites, ∀ H, (R j H).card ≤ D)
    (cover : ∀ S ∈ U.powersetCard a, ∀ H ∈ (U \ S).powersetCard a, ∃ j ∈ sites,
      r ≤ (((U \ S) \ H) ∩ L j S).card ∨ r ≤ (((U \ S) \ H) ∩ R j H).card) :
    (U.card - a).choose a ≤ 2 * sites.card * D.choose r * (U.card - a - r).choose a := by
  let F := U.powersetCard a
  let allPairs := pairs F fun S => (U \ S).powersetCard a
  have total : allPairs.card = F.card * (U.card - a).choose a := by
    unfold allPairs
    rw [pairs_card]
    apply sum_const_nat
    intro S hS
    obtain ⟨sub, size⟩ := mem_powersetCard.mp hS
    rw [card_powersetCard, card_sdiff sub, size]
  have sub : allPairs ⊆ pool U a r sites L ∪ (pool U a r sites R).image Prod.swap := by
    rintro ⟨S,H⟩ h
    obtain ⟨hs, hh⟩ := (pairs_mem _ _ S H).mp h
    obtain ⟨j,hj,hjL|hjR⟩ := cover S hs H hh
    · exact mem_union_left _ (in_pool U S H a r sites L j hj hs hh hjL)
    apply mem_union_right
    refine mem_image.mpr ⟨(H,S), ?_, rfl⟩
    obtain ⟨ss, cs⟩ := mem_powersetCard.mp hs
    obtain ⟨sh, ch⟩ := mem_powersetCard.mp hh
    have flip : (U \ H) \ S = (U \ S) \ H := by
      ext i
      simp only [mem_sdiff]
      tauto
    apply in_pool U H S a r sites R j hj
    · exact mem_powersetCard.mpr ⟨Subset.trans sh sdiff_subset, ch⟩
    · exact mem_powersetCard.mpr ⟨fun x hx => mem_sdiff.mpr ⟨ss hx,
        fun hx' => (mem_sdiff.mp (sh hx')).2 hx⟩, cs⟩
    · rwa [flip]
  have fpos : 0 < F.card := by
    unfold F
    rw [card_powersetCard]
    exact Nat.choose_pos ha
  apply Nat.le_of_mul_le_mul_left _ fpos
  rw [← total]
  refine (card_le_card sub).trans (card_union_le _ _ |>.trans ?_)
  exact (Nat.add_le_add (pool_count U a r D sites L left)
    (card_image_le.trans (pool_count U a r D sites R right))).trans
      (by unfold F; exact le_of_eq (by ring))

/-- Comparing the exact incidence count with sampling with replacement.
    The common factor g-r over a+g-r is at most g over a+g. -/
lemma ratio (a g r : ℕ) (rg : r ≤ g) :
    (a + g - r).choose a * (a + g)^r ≤ (a+g).choose a * g^r := by
  induction r with
  | zero => simp
  | succ r ih =>
    have ip := ih (by omega)
    have step : (a+g-(r+1)).choose a * (a+g-r) =
        (a+g-r).choose a * (g-r) := by
      have e := Nat.choose_mul_succ_eq (a+g-(r+1)) a
      rw [show a+g-(r+1)+1 = a+g-r by omega, show a+g-r-a = g-r by omega] at e
      exact e
    have scale : (g-r)*(a+g) ≤ (a+g-r)*g := by
      rw [Nat.sub_mul, Nat.sub_mul, Nat.mul_comm g (a+g)]
      exact Nat.sub_le_sub_left (Nat.mul_le_mul_left r (by omega)) _
    apply Nat.le_of_mul_le_mul_left _ (show 0 < a+g-r by omega)
    calc
      _ = ((a+g-(r+1)).choose a * (a+g-r)) * (a+g)^r * (a+g) := by ring
      _ = (a+g-r).choose a * (a+g)^r * ((g-r)*(a+g)) := by rw [step]; ring
      _ ≤ ((a+g).choose a * g^r) * ((a+g-r)*g) := Nat.mul_le_mul ip scale
      _ = _ := by ring

/-- The site bound (14), with denominators cleared. For graph inputs
    the two lists are intersections with the active bridge positions,
    truncated to empty above the prediction budget D. -/
theorem bound (U : Finset E) (a g r D : ℕ) (sites : Finset J)
    (L R : J → Finset E → Finset E)
    (size : U.card = 2*a+g) (rg : r ≤ g)
    (left : ∀ j ∈ sites, ∀ S, (L j S).card ≤ D)
    (right : ∀ j ∈ sites, ∀ H, (R j H).card ≤ D)
    (cover : ∀ S ∈ U.powersetCard a, ∀ H ∈ (U \ S).powersetCard a, ∃ j ∈ sites,
      r ≤ (((U \ S) \ H) ∩ L j S).card ∨ r ≤ (((U \ S) \ H) ∩ R j H).card) :
    (a+g)^r ≤ 2 * sites.card * D.choose r * g^r := by
  have cnt := count U a r D sites L R (by omega) left right cover
  rw [show U.card - a = a+g by omega] at cnt
  apply Nat.le_of_mul_le_mul_left _ (Nat.choose_pos (show a ≤ a+g by omega))
  calc
    _ ≤ _ := Nat.mul_le_mul_right ((a+g)^r) cnt
    _ = (2 * sites.card * D.choose r) * ((a+g-r).choose a * (a+g)^r) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ (ratio a g r rg)
    _ = _ := by ring

#print axioms hitCount
#print axioms count
#print axioms ratio
#print axioms bound
end LossCounting
