import SlqAssembly
import SlqSpanning

/- Close the local support premise of SlqAssembly.fromBases.
   Words are indexed by their non-one coordinates and by the subset
   on which the middle symbol is three. -/
namespace SlqComplete
open Finset SlqAssembly FixedCounts AddressBudget
noncomputable section

variable {M m d R J t : ℕ}
abbrev Positions (M : ℕ) := Finset (Fin M)
abbrev Label (M : ℕ) := Positions M × Positions M

def column (a : Label M) (i : Fin M) : ℕ :=
  if i ∈ a.1 then if i ∈ a.2 then 3 else 2 else 1

def first (a : Label M) (X : Positions M) (i : Fin M) : Fin 5 :=
  if i ∈ a.1 then
    if i ∈ a.2 then (if i ∈ X then 4 else 2) else (if i ∈ X then 3 else 1)
  else 0

def second (a : Label M) (Y : Positions M) (i : Fin M) : Fin 4 :=
  if i ∈ a.1 then (if i ∈ a.2 then 3 else 2) else (if i ∈ Y then 1 else 0)

def twos (w : Fin M → ℕ) := univ.filter (fun i => w i = 2)

theorem firstColumn (a : Label M) (X : Positions M) (i : Fin M) :
    colA (first a X i) = column a i := by
  unfold first column
  split_ifs <;> decide

theorem secondRow (a : Label M) (Y : Positions M) (i : Fin M) :
    rowB (second a Y i) = column a i := by
  unfold second column
  split_ifs <;> decide

theorem firstIndex (a : Label M) {X : Positions M} (hX : X ⊆ a.1) :
    twos (rowA ∘ first a X) = X := by
  ext i
  simp only [twos, mem_filter, mem_univ, true_and, Function.comp_apply]
  have h : i ∈ X → i ∈ a.1 := fun hi => hX hi
  by_cases hi : i ∈ a.1
  · by_cases hj : i ∈ a.2 <;> by_cases hk : i ∈ X <;> simp [first, hi, hj, hk, rowA]
  · simp [first, hi, mt h hi, rowA]

theorem secondIndex (a : Label M) {Y : Positions M} (hY : Y ⊆ a.1ᶜ) :
    twos (colB ∘ second a Y) = Y := by
  ext i
  simp only [twos, mem_filter, mem_univ, true_and, Function.comp_apply]
  by_cases hi : i ∈ a.1
  · have h : i ∉ Y := fun hy => mem_compl.mp (hY hy) hi
    by_cases hj : i ∈ a.2 <;> simp [second, hi, hj, h, colB]
  · by_cases hj : i ∈ Y <;> simp [second, hi, hj, colB]

theorem nonunit (a : Label M) : (univ.filter (fun i => column a i ≠ 1)) = a.1 := by
  ext i
  by_cases hi : i ∈ a.1 <;> by_cases hj : i ∈ a.2 <;> simp [column, hi, hj]

theorem threes (a : Label M) (ha : a.2 ⊆ a.1) :
    (univ.filter (fun i => column a i = 3)) = a.2 := by
  ext i
  by_cases hi : i ∈ a.2
  · simp [column, hi, ha hi]
  · by_cases hj : i ∈ a.1 <;> simp [column, hi, hj]

theorem weight (w : Fin M → ℕ) (c : ℕ) :
    (∑ i, mark (w i) c) = ((univ.filter (fun i => w i = c)).card : ℤ) := by
  unfold mark
  exact sum_boole _ _

theorem ones (a : Label M) :
    (∑ i, mark (column a i) 1) = (a.1ᶜ.card : ℤ) := by
  have h : (univ.filter (fun i => column a i = 1)) = a.1ᶜ := by
    ext i
    by_cases hi : i ∈ a.1 <;> by_cases hj : i ∈ a.2 <;> simp [column, hi, hj]
  rw [weight, h]

theorem labels (m d : ℕ) :
    ∃ f : Fin (cols m d) → Label (m+2*d), Function.Injective f ∧
      (∀ j, (f j).1.card = m) ∧ (∀ j, (f j).2 ⊆ (f j).1) := by
  let M := m+2*d
  let outer := powersetCard m (univ : Positions M)
  let inner (S : Positions M) := S.powerset.image (fun T => (S,T))
  let all := outer.biUnion inner
  have disjoint : (outer : Set (Positions M)).PairwiseDisjoint inner := by
    intro A _ B _ h
    refine Finset.disjoint_left.mpr ?_
    intro z hz hz'
    obtain ⟨X, _, hx⟩ := mem_image.mp hz
    obtain ⟨Y, _, hy⟩ := mem_image.mp hz'
    exact h (congrArg Prod.fst (hx.trans hy.symm))
  have size : all.card = cols m d := by
    rw [show all = outer.biUnion inner from rfl, card_biUnion disjoint]
    have aux (S : Positions M) (hs : S ∈ outer) : (inner S).card = 2^m := by
      have inj : Function.Injective (fun T : Positions M => (S,T)) :=
        fun _ _ he => congrArg Prod.snd he
      dsimp only [inner]
      rw [card_image_of_injective _ inj, card_powerset, (mem_powersetCard.mp hs).2]
    rw [sum_const_nat aux]
    simp [outer, M, cols, card_powersetCard]
  let e : Fin (cols m d) ≃ ↥all :=
    (Fintype.equivFinOfCardEq ((Fintype.card_coe all).trans size)).symm
  have good (j : Fin (cols m d)) : (e j).val.1.card = m ∧ (e j).val.2 ⊆ (e j).val.1 := by
    obtain ⟨S, hs, h⟩ := mem_biUnion.mp (e j).property
    obtain ⟨T, ht, he⟩ := mem_image.mp h
    rw [← he]
    exact ⟨(mem_powersetCard.mp hs).2, mem_powerset.mp ht⟩
  exact ⟨fun j => (e j).val, fun _ _ eq => e.injective (Subtype.ext eq),
    fun j => (good j).1, fun j => (good j).2⟩

#print axioms labels

theorem middleChoose (d : ℕ) : 2^d ≤ (2*d).choose d := by
  induction d with
  | zero => decide
  | succ d ih =>
    have he : (2*d+1).choose (d+1) = (2*d+1).choose d := by
      have h := Nat.choose_symm (show d ≤ 2*d+1 by omega)
      rw [show 2*d+1-d = d+1 by omega] at h
      exact h
    have hl := ih.trans (Nat.choose_le_choose d (show 2*d ≤ 2*d+1 by omega))
    rw [show 2*(d+1) = 2*d+1+1 by omega, Nat.choose_succ_succ, he, pow_succ]
    omega

theorem slack (ht : 65536 ≤ t) (lo : 2*t ≤ 2^d) (hi : 2^d ≤ 4*t) (hm : m = t/64) :
    cols m d * (2^rows m d - 1) < 2^(2^m) ∧
    cols m d * (2^t - 1) < 2^((2*d).choose d) := by
  let k := Nat.log 2 t
  let M := m+2*d
  have hk : 16 ≤ k := Nat.le_log_of_pow_le (by decide) (by omega)
  have hkt : 2^k ≤ t := Nat.pow_log_le_self _ (by omega)
  have ht' : t < 2^(k+1) := Nat.lt_pow_succ_log_self (by decide) _
  have hd : d ≤ k+2 := by
    by_contra h
    have he := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : k+1+2 ≤ d)
    rw [pow_add] at he
    omega
  have hr := reserve hk
  have htm := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : k+1 ≤ m)
  have hM : 32*M ≤ t := by unfold M; omega
  have small (D : ℕ) : cols m d * (2^D-1) ≤ 2^(2*M+D) := by
    have hcol : cols m d ≤ 2^(2*M) := by
      refine (Nat.mul_le_mul_right (2^m)
        (Nat.choose_le_two_pow M m (by unfold M; omega)).le).trans ?_
      rw [← pow_add]
      exact Nat.pow_le_pow_right (by decide) (by unfold M; omega)
    rw [pow_add]
    exact Nat.mul_le_mul hcol (Nat.sub_le _ _)
  constructor
  · refine (small _).trans_lt (Nat.pow_lt_pow_right (by decide) ?_)
    change 2*M+(2^m-(2*M+2)) < 2^m
    omega
  · refine (small _).trans_lt (Nat.pow_lt_pow_right (by decide) ?_)
    have := lo.trans (middleChoose d)
    omega

#print axioms slack


theorem supportFamily (f : Fin J → Label M) (hinj : Function.Injective f)
    (hsize : ∀ j, (f j).1.card = m) (hsub : ∀ j, (f j).2 ⊆ (f j).1)
    (hm : M = m+2*d) (leftSize : J*(2^R-1) < 2^(2^m))
    (rightSize : J*(2^t-1) < 2^((2*d).choose d)) :
    Nonempty (Words.Supports M m d R J t) := by
  have hcomp (j : Fin J) : (f j).1ᶜ.card = 2*d := by
    rw [card_compl, hsize, Fintype.card_fin]
    omega
  let rowsAt (j : Fin J) := (f j).1.powerset
  let bitsAt (j : Fin J) := powersetCard d (f j).1ᶜ
  have hRows (j : Fin J) : J*(2^R-1) < 2^(rowsAt j).card := by
    simpa only [rowsAt, card_powerset, hsize] using leftSize
  have hBits (j : Fin J) : J*(2^t-1) < 2^(bitsAt j).card := by
    simpa only [bitsAt, card_powersetCard, hcomp] using rightSize
  obtain ⟨P, X, bp, xp, hp⟩ := SlqSpanning.chooseRows R rowsAt hRows
  obtain ⟨Q, Y, bq, yq, hq⟩ := SlqSpanning.chooseRows t bitsAt hBits
  have hX (j r) : X j r ⊆ (f j).1 := mem_powerset.mp (xp j r)
  have hY (e k) : Y e k ⊆ (f e).1ᶜ := (mem_powersetCard.mp (yq e k)).1
  have hcard (e k) : (Y e k).card = d := (mem_powersetCard.mp (yq e k)).2
  choose U hu using fun j (i : Fin R) => hp j (fun h => if h = i then 1 else 0)
  choose V hv using fun e => hq e (fun b => (2 : ℝ)^b.val)
  refine ⟨{
    A := fun j r => first (f j) (X j r)
    B := fun e k => second (f e) (Y e k)
    matchCol := ?_
    colWeight := ?_
    rowWeight := ?_
    digitWeight := ?_
    free := ?_
    p := fun w => P (twos w)
    q := fun w => Q (twos w)
    bp := fun w => bp (twos w)
    bq := fun w => bq (twos w)
    U := U
    V := V
    left := ?_
    right := ?_
  }⟩
  · intro j e r k
    simp_rw [firstColumn, secondRow]
    constructor
    · intro h
      have hcol : column (f j) = column (f e) := funext h
      apply hinj
      apply Prod.ext
      · rw [← nonunit (f j), ← nonunit (f e), hcol]
      · rw [← threes (f j) (hsub j), ← threes (f e) (hsub e), hcol]
    · rintro rfl i
      rfl
  · intro j r
    simp_rw [firstColumn]
    rw [ones, hcomp]
    simp
  · intro e k
    simp_rw [secondRow]
    rw [ones, hcomp]
    simp
  · intro e k
    refine (weight (colB ∘ second (f e) (Y e k)) 2).trans ?_
    change ((twos (colB ∘ second (f e) (Y e k))).card : ℤ) = _
    rw [secondIndex _ (hY e k), hcard]
  · intro j r
    simp_rw [firstColumn]
    rw [nonunit, hsize]
  · intro j i h
    simp_rw [firstIndex _ (hX j _)]
    exact hu j i h
  · intro e b
    simp_rw [secondIndex _ (hY e _)]
    exact hv e b

theorem data : LocalData := by
  intro t ht d lo hi
  obtain ⟨f, hinj, size, sub⟩ := labels (t/64) d
  obtain ⟨hl, hr⟩ := slack ht lo hi rfl
  exact supportFamily f hinj size sub rfl hl hr

/-- For each sufficiently large side, one exact deterministic common list,
    linear in the readings, with every table entry charged. -/
theorem full (u : ℕ) (hu : 0 < u) (big : 1048576 < Nat.log 2 u) :
    ∃ s storage : ℕ, Nat.log 2 u * s ≤ 1048576*u^2 ∧ s < u^2 ∧
      storage ≤ u^3 ∧ SignedAddress.ListScheme u s storage :=
  SlqAssembly.fromBases data u hu big

#print axioms data
#print axioms full

end
end SlqComplete
