import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Finset.Powerset

/-!
A finite lower bound for any number of mutually nonadjacent blocks.
After restriction, one gate can see a word from at most one varying block.
It may also read any lower-ranked answers. Only gates in T are recorded.
-/
namespace MixingCheck
open Finset

section Crossing
variable {Block Word Gate : Type*}

def diag (w : Word) : Block → Word := fun _ => w

/-- Equal diagonal records imply agreement on every mixed input in the class.
Unrecorded gates may read arbitrarily many previously computed answers. -/
theorem mix (rank : Gate → ℕ) (touch : Gate → Option Block) (T : Finset Gate)
    (run : (Block → Word) → Gate → Bool)
    (charged : ∀ g b, touch g = some b → g ∈ T)
    (determined : ∀ g x y, (∀ b, touch g = some b → x b = y b) →
      (∀ j, rank j < rank g → run x j = run y j) → run x g = run y g)
    (a : Word) (x : Block → Word)
    (agree : ∀ b g, g ∈ T → run (diag (x b)) g = run (diag a) g) :
    ∀ g, run x g = run (diag a) g := by
  have allRuns (n : ℕ) : ∀ g, rank g = n →
      run x g = run (diag a) g ∧ ∀ b, run (diag (x b)) g = run (diag a) g := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro g eq
      have prev := fun j (hj : rank j < rank g) => ih (rank j) (hj.trans_eq eq) j rfl
      have ds (b : Block) : run (diag (x b)) g = run (diag a) g := by
        cases e : touch g with
        | none =>
          exact determined g _ _ (by simp [e]) (fun j hj => (prev j hj).2 b)
        | some c => exact agree b g (charged g c e)
      refine ⟨?_, ds⟩
      cases e : touch g with
      | none => exact determined g _ _ (by simp [e]) (fun j hj => (prev j hj).1)
      | some b =>
        refine Eq.trans (determined g x (diag (x b)) ?_ ?_) (ds b)
        · intro c hc
          cases Option.some.inj (e.symm.trans hc)
          rfl
        · intro j hj
          exact (prev j hj).1.trans ((prev j hj).2 b).symm
  exact fun g => (allRuns _ g rfl).1

/-- Take the largest nonempty fiber. The code need not hit every record. -/
theorem largest {R : Type*} [Fintype R] [DecidableEq R]
    [Fintype Word] [Nonempty Word] (tag : Word → R) :
    ∃ a, Fintype.card Word ≤ Fintype.card R * #{w | tag w = tag a} := by
  let cell (r : R) := univ.filter fun w => tag w = r
  obtain ⟨a, _, best⟩ := exists_max_image univ (fun w => (cell (tag w)).card) univ_nonempty
  refine ⟨a, ?_⟩
  by_contra! small
  obtain ⟨r, hr⟩ := Fintype.exists_lt_card_fiber_of_mul_lt_card tag small
  change (cell (tag a)).card < (cell r).card at hr
  obtain ⟨w, hw⟩ := card_pos.mp (Nat.zero_le _ |>.trans_lt hr)
  have he : tag w = r := (mem_filter.mp hw).2
  exact (not_lt_of_ge (best w (mem_univ w))) (he.symm ▸ hr)

/-- Accepted tuples embed in the positive catalogue by restoring the
fixed positions. The left side counts independent choices of the words. -/
theorem recordBound [Fintype Block] [Fintype Word] [Nonempty Word]
    (rank : Gate → ℕ) (touch : Gate → Option Block) (T : Finset Gate)
    (run : (Block → Word) → Gate → Bool)
    (charged : ∀ g b, touch g = some b → g ∈ T)
    (determined : ∀ g x y, (∀ b, touch g = some b → x b = y b) →
      (∀ j, rank j < rank g → run x j = run y j) → run x g = run y g)
    (out : Gate) (yes : ∀ w, run (diag w) out = true)
    (Y : Finset (Block → Word)) (sound : ∀ x, run x out = true → x ∈ Y) :
    Fintype.card Word ^ Fintype.card Block ≤
      (2 ^ T.card) ^ Fintype.card Block * Y.card := by
  classical
  let tag (w : Word) : ↥T → Bool := fun g => run (diag w) g.val
  obtain ⟨a, bound⟩ := largest tag
  let C := univ.filter fun w => tag w = tag a
  let pack : (Block → ↥C) → ↥Y := fun x =>
    ⟨fun b => (x b).val, sound _ (by
      refine (mix rank touch T run charged determined a (fun b => (x b).val) ?_ out).trans (yes a)
      intro b g hg
      have he : tag (x b).val = tag a := (mem_filter.mp (x b).property).2
      exact congrFun he ⟨g, hg⟩)⟩
  have inj : Function.Injective pack := by
    intro x y e
    funext b
    exact Subtype.ext (congrFun (congrArg Subtype.val e) b)
  have count := Fintype.card_le_of_injective pack inj
  rw [Fintype.card_fun, Fintype.card_coe, Fintype.card_coe] at count
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_coe] at bound
  have raised := Nat.pow_le_pow_left bound (Fintype.card Block)
  rw [mul_pow] at raised
  exact raised.trans (Nat.mul_le_mul_left _ count)

#print axioms MixingCheck.mix
#print axioms MixingCheck.largest
#print axioms MixingCheck.recordBound
end Crossing

section Sampling
variable {G S : Type*} [DecidableEq G]

/-- A given set of at most D readers is covered by at least this many
samples, by padding to D then freely filling the remaining slots. -/
theorem covers (A R : Finset G) (k D : ℕ) (sub : R ⊆ A)
    (small : R.card ≤ D) (dk : D ≤ k) (ka : k ≤ A.card) :
    (A.card - D).choose (k - D) ≤
      #((A.powersetCard k).filter fun U => R ⊆ U) := by
  obtain ⟨P, rp, pa, sz⟩ := exists_subsuperset_card_eq sub small (dk.trans ka)
  have cnt : #((A \ P).powersetCard (k-D)) = (A.card - D).choose (k-D) := by
    rw [card_powersetCard, card_sdiff pa, sz]
  have apart (X : Finset G) (hx : X ∈ (A \ P).powersetCard (k-D)) : Disjoint P X := by
    exact disjoint_left.mpr fun _ p x => (mem_sdiff.mp ((mem_powersetCard.mp hx).1 x)).2 p
  rw [← cnt]
  apply card_le_card_of_injOn (fun X => P ∪ X)
  · intro X hx
    obtain ⟨inc, size⟩ := mem_powersetCard.mp hx
    refine mem_filter.mpr ⟨mem_powersetCard.mpr ⟨union_subset pa (inc.trans sdiff_subset), ?_⟩,
      rp.trans subset_union_left⟩
    rw [card_union_of_disjoint (apart X hx), sz, size]
    omega
  · intro X hx Y hy eq
    change P ∪ X = P ∪ Y at eq
    exact (union_sdiff_cancel_left (apart X hx)).symm.trans
      ((congrArg (fun Z => Z \ P) eq).trans (union_sdiff_cancel_left (apart Y hy)))

/-- Uniform k-subsets contain all D fixed gates with probability at least
(k / (2A))^D when 2D ≤ k. Work over naturals, without rounding the ratio. -/
theorem coverageRatio (A k D : ℕ) (dk : 2 * D ≤ k) (ka : k ≤ A) :
    A.choose k * k^D ≤ (A-D).choose (k-D) * (2*A)^D := by
  induction D with
  | zero => simp
  | succ d ih =>
    have step : (A-d).choose (k-d) * (k-d) =
        (A-d) * (A-(d+1)).choose (k-(d+1)) := by
      have h := (Nat.succ_mul_choose_eq (A-(d+1)) (k-(d+1))).symm
      rw [show (A-(d+1)).succ = A-d by omega, show (k-(d+1)).succ = k-d by omega] at h
      exact h
    rw [pow_succ, pow_succ, ← mul_assoc]
    calc
      _ ≤ ((A-d).choose (k-d) * (2*A)^d) * (2*(k-d)) :=
        Nat.mul_le_mul (ih (by omega)) (by omega)
      _ = ((A-d).choose (k-d) * (k-d)) * (2*(2*A)^d) := by ac_rfl
      _ = (A-d) * ((A-(d+1)).choose (k-(d+1)) * (2*(2*A)^d)) := by
        rw [step, mul_assoc]
      _ ≤ A * ((A-(d+1)).choose (k-(d+1)) * (2*(2*A)^d)) :=
        Nat.mul_le_mul_right _ (Nat.sub_le _ _)
      _ = _ := by ac_rfl

/-- Combine fixed-size sampling with any bound m on covered suffixes.
Neighborhoods can overlap or coincide, and some can be empty. -/
theorem sampleCost (A : Finset G) (light : Finset S) (readers : S → Finset G)
    (k D m : ℕ) (dk : 2 * D ≤ k) (ka : k ≤ A.card)
    (inside : ∀ i ∈ light, readers i ⊆ A)
    (cap : ∀ i ∈ light, (readers i).card ≤ D)
    (few : ∀ U ∈ A.powersetCard k, #(light.filter fun i => readers i ⊆ U) ≤ m) :
    light.card * k^D ≤ m * (2*A.card)^D := by
  have both : light.card * (A.card-D).choose (k-D) ≤ (A.powersetCard k).card * m := by
    refine card_mul_le_card_mul (fun i U => readers i ⊆ U) ?_ few
    exact fun i hi => covers A _ _ _ (inside i hi) (cap i hi) (by omega) ka
  rw [card_powersetCard] at both
  apply Nat.le_of_mul_le_mul_left _ (Nat.choose_pos ka)
  calc
    _ = light.card * (A.card.choose k * k^D) := by ac_rfl
    _ ≤ light.card * ((A.card-D).choose (k-D) * (2*A.card)^D) :=
      Nat.mul_le_mul_left _ (coverageRatio _ _ _ dk ka)
    _ = light.card * (A.card-D).choose (k-D) * (2*A.card)^D := by rw [mul_assoc]
    _ ≤ A.card.choose k * m * (2*A.card)^D := Nat.mul_le_mul_right _ both
    _ = _ := by rw [mul_assoc]

#print axioms MixingCheck.covers
#print axioms MixingCheck.coverageRatio
#print axioms MixingCheck.sampleCost
end Sampling

end MixingCheck
