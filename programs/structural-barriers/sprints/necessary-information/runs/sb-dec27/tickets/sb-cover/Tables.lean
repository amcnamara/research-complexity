import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/-! A finite greedy packing for the tables in the exclusion example. -/

namespace ExclusionTables

open Finset

abbrev Table (n : ℕ) := Fin n → Fin (n^2)

variable {n : ℕ}

def agree (v w : Table n) : Finset (Fin n) :=
  univ.filter fun i => v i = w i

def near (d : ℕ) (v : Table n) : Finset (Table n) :=
  univ.filter fun w => d + 1 ≤ #(agree v w)

def fixedOn (v : Table n) (S : Finset (Fin n)) : Finset (Table n) :=
  univ.filter fun w => ∀ i ∈ S, v i = w i

private theorem fixed_bound (v : Table n) (S : Finset (Fin n)) :
    #(fixedOn v S) ≤ (n^2)^(n-#S) := by
  let rest : ↥(fixedOn v S) → (↥(Sᶜ) → Fin (n^2)) := fun w i => w.val i.val
  have inj : Function.Injective rest := by
    intro a b e
    apply Subtype.ext
    funext i
    by_cases hi : i ∈ S
    · exact ((mem_filter.mp a.property).2 i hi).symm.trans
        ((mem_filter.mp b.property).2 i hi)
    · exact congrFun e ⟨i, mem_compl.mpr hi⟩
  simpa only [Fintype.card_coe, Fintype.card_fun, Fintype.card_fin, card_compl]
    using Fintype.card_le_of_injective rest inj

private theorem near_bound (v : Table n) (d : ℕ) :
    #(near d v) ≤ n^(d+1) * (n^2)^(n-(d+1)) := by
  let sets := powersetCard (d+1) (univ : Finset (Fin n))
  have sub : near d v ⊆ sets.biUnion (fixedOn v) := by
    intro w hw
    obtain ⟨S, hs, size⟩ := exists_subset_card_eq (mem_filter.mp hw).2
    refine mem_biUnion.mpr ⟨S, mem_powersetCard.mpr ⟨subset_univ _, size⟩, ?_⟩
    exact mem_filter.mpr ⟨mem_univ _, fun i hi => (mem_filter.mp (hs hi)).2⟩
  have sets_bound : #sets ≤ n^(d+1) := by
    simpa [sets] using Nat.choose_le_pow n (d+1)
  refine (card_le_card sub).trans ((card_biUnion_le_card_mul sets (fixedOn v)
    _ ?_).trans (Nat.mul_le_mul_right _ sets_bound))
  intro S hs
  simpa only [(mem_powersetCard.mp hs).2] using fixed_bound v S

def spaced (d : ℕ) (F : Finset (Table n)) : Prop :=
  ∀ v ∈ F, ∀ w ∈ F, v ≠ w → #(agree v w) ≤ d

/-- A maximum family covers the entire space by agreement neighborhoods. -/
private theorem maximal_cover (d : ℕ) (hd : d < n) :
    ∃ F : Finset (Table n), spaced d F ∧ univ ⊆ F.biUnion (near d) := by
  classical
  let families := (univ : Finset (Table n)).powerset.filter (spaced d)
  have hn : families.Nonempty :=
    ⟨∅, by simp [families, spaced]⟩
  obtain ⟨F, hf, best⟩ := exists_max_image families card hn
  have good := (mem_filter.mp hf).2
  refine ⟨F, good, ?_⟩
  intro w _
  by_contra miss
  have fresh (v) (hv : v ∈ F) : #(agree v w) ≤ d := by
    by_contra! h
    exact miss (mem_biUnion.mpr ⟨v, hv, mem_filter.mpr ⟨mem_univ _, h⟩⟩)
  have out : w ∉ F := by
    intro hw
    have h := fresh w hw
    simp [agree] at h
    omega
  have next : spaced d (insert w F) := by
    intro a ha b hb hab
    rcases mem_insert.mp ha with rfl|ina
    · rcases mem_insert.mp hb with rfl|inb
      · exact False.elim (hab rfl)
      · have sym : agree a b = agree b a := by ext; simp [agree, eq_comm]
        rw [sym]
        exact fresh b inb
    · rcases mem_insert.mp hb with rfl|inb
      · exact fresh a ina
      · exact good a ina b inb hab
  have le := best (insert w F)
    (mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), next⟩)
  rw [card_insert_of_not_mem out] at le
  omega

/-- The entries satisfy the agreement premise of ExcludedPositions.dichotomy
with n^(d+1) distinct table labels and an alphabet of size n^2. -/
theorem tables (n d : ℕ) (hd : d < n) :
    ∃ entry : Fin (n^(d+1)) → Fin n → Fin (n^2),
      ∀ v w, v ≠ w → ∃ S : Finset (Fin n), S.card ≤ d ∧
        ∀ i ∉ S, entry v i ≠ entry w i := by
  classical
  obtain ⟨F, good, cover⟩ := maximal_cover d hd
  let volume := n^(d+1) * (n^2)^(n-(d+1))
  have big : (n^2)^n ≤ #F * volume := by
    have h := (card_le_card cover).trans (card_biUnion_le_card_mul F (near d)
      volume (fun v _ => near_bound v d))
    simpa only [card_univ, Table, Fintype.card_fun, Fintype.card_fin] using h
  have size : n^(d+1) ≤ #F := by
    have pos : 0 < volume :=
      Nat.mul_pos (Nat.pow_pos (by omega)) (Nat.pow_pos (Nat.pow_pos (by omega)))
    apply le_of_mul_le_mul_right _ pos
    have eq : n^(d+1) * volume = (n^2)^n := by
      unfold volume
      rw [← mul_assoc, ← sq, ← pow_mul, mul_comm (d+1) 2, pow_mul,
        ← pow_add, Nat.add_sub_of_le hd]
    exact eq.le.trans big
  obtain ⟨f⟩ : Nonempty (Fin (n^(d+1)) ↪ ↥F) :=
    Function.Embedding.nonempty_of_card_le (by simpa using size)
  refine ⟨fun v => (f v).val, ?_⟩
  intro v w diff
  have ne : (f v).val ≠ (f w).val :=
    fun e => diff (f.injective (Subtype.ext e))
  exact ⟨agree (f v).val (f w).val, good _ (f v).property _ (f w).property ne,
    fun i hi e => hi (mem_filter.mpr ⟨mem_univ _, e⟩)⟩

#print axioms tables

end ExclusionTables
