import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Equal-weight substitution, a common filling, and the number of bits
required to distinguish the resulting product of layers. -/
namespace WeightCharge
open Finset

section Copies
variable {P A M : Type} [DecidableEq P]

/-- A collision at one common setting lets us replace any still unchanged
copy in the current balanced table. The transport assumption is only needed
on the indicated prefix orbit. -/
theorem orbit (Y : Finset (P → A)) (S : Finset P) (bal : A → Prop)
    (a b : A) (ha : bal a) (hb : bal b) (ne : a ≠ b) (msg : A → M)
    (seed : (fun _ => a) ∈ Y) (small : Y.card < 2 ^ S.card)
    (transport : ∀ f ∈ Y, (∀ p, bal (f p)) → ∀ i ∈ S,
      msg (f i) = msg b → Function.update f i b ∈ Y) :
    msg a ≠ msg b := by
  intro eq
  let w (U : Finset P) : P → A := fun p => if p ∈ U then b else a
  have step (U : Finset P) (hu : U ⊆ S) : w U ∈ Y := by
    induction U using Finset.induction_on with
    | empty => simpa [w] using seed
    | @insert p U hp ih =>
      obtain ⟨hps, us⟩ := insert_subset_iff.mp hu
      have atp : msg (w U p) = msg b := by simp [w, hp, eq]
      have all (q : P) : bal (w U q) := by
        unfold w
        split <;> assumption
      have upd : w (insert p U) = Function.update (w U) p b := by
        funext q
        by_cases h : q = p
        · subst q
          simp [w]
        · simp [w, h]
      rw [upd]
      exact transport _ (ih us) all p hps atp
  have size : S.powerset.card ≤ Y.card := by
    apply card_le_card_of_injOn w (fun u hu => step u (mem_powerset.mp hu))
    intro u _ v _ h
    ext p
    have e := congrFun h p
    by_cases hu : p ∈ u <;> by_cases hv : p ∈ v <;>
      simp_all only [w, hu, hv, ↓reduceIte, ne, Ne.symm ne, iff_self,
        not_false_eq_true, iff_false, iff_true]
  rw [card_powerset] at size
  omega
end Copies

section Balance
variable {X : Type} [Fintype X] [DecidableEq X]

/-- The support has the reference weight, with at most s changes of each sign. -/
def near (b : Finset X) (s : ℕ) (x : Finset X) : Prop :=
  x.card = b.card ∧ (x \ b).card ≤ s ∧ (b \ x).card ≤ s

/-- One filling F outside I works for all assignments of the indicated weight.
The proof trims or extends the reference on the complement. -/
theorem fill (b I : Finset X) (r : ℕ)
    (enough : I.card ≤ b.card) (room : b.card + I.card ≤ Fintype.card X)
    (hr : r ≤ I.card) :
    ∃ F : Finset X, Disjoint F I ∧ ∀ U ⊆ I, U.card = r → near b I.card (F ∪ U) := by
  have capacity : b.card - r ≤ (univ \ I).card := by
    rw [card_sdiff (subset_univ _), card_univ]
    omega
  have ex : ∃ F : Finset X, F ⊆ univ \ I ∧ F.card = b.card - r ∧
      (F ⊆ b ∨ b \ I ⊆ F) := by
    have sub : b \ I ⊆ univ \ I := sdiff_subset_sdiff (subset_univ _) (Subset.refl _)
    by_cases h : (b \ I).card ≤ b.card - r
    · obtain ⟨F, lo, hi, eq⟩ := exists_subsuperset_card_eq sub h capacity
      exact ⟨F, hi, eq, Or.inr lo⟩
    · obtain ⟨F, lo, eq⟩ := exists_subset_card_eq (le_of_not_ge h)
      exact ⟨F, lo.trans sub, eq, Or.inl (lo.trans sdiff_subset)⟩
  obtain ⟨F, sub, size, comparable⟩ := ex
  have dis : Disjoint F I :=
    disjoint_left.mpr fun _ hf => (mem_sdiff.mp (sub hf)).2
  refine ⟨F, dis, ?_⟩
  intro U hu n
  have tot : (F ∪ U).card = b.card := by
    rw [card_union_of_disjoint (dis.mono_right hu), size, n]
    omega
  have equal : ((F ∪ U) \ b).card = (b \ (F ∪ U)).card := by
    have lhs := card_sdiff_add_card_inter (F ∪ U) b
    have rhs := card_sdiff_add_card_inter b (F ∪ U)
    rw [inter_comm, tot] at lhs
    omega
  refine ⟨tot, ?_⟩
  rcases comparable with low | high
  · have lim : ((F ∪ U) \ b).card ≤ I.card := by
      apply card_le_card
      intro x hx
      obtain ⟨inU, out⟩ := mem_sdiff.mp hx
      exact hu ((mem_union.mp inU).resolve_left (fun hf => out (low hf)))
    exact ⟨lim, equal ▸ lim⟩
  · have lim : (b \ (F ∪ U)).card ≤ I.card := by
      apply card_le_card
      intro x hx
      obtain ⟨inB, out⟩ := mem_sdiff.mp hx
      by_contra outI
      exact out (mem_union_left _ (high (mem_sdiff.mpr ⟨inB, outI⟩)))
    exact ⟨equal.symm ▸ lim, lim⟩

theorem middle_count (s : ℕ) : 2 ^ s ≤ (s + 1) * s.choose (s / 2) := by
  calc
    2 ^ s = ∑ j ∈ range (s + 1), s.choose j := (Nat.sum_range_choose s).symm
    _ ≤ ∑ _j ∈ range (s + 1), s.choose (s / 2) :=
      sum_le_sum fun j _ => Nat.choose_le_middle j s
    _ = _ := by simp

/-- On a product of capped faces, one joint bit vector encodes every combination
of the retained middle layers. The shared cut and optional oracle answers are
represented by bits, and obs is the fixed list of actual outputs. -/
theorem joint {P O : Type} [Fintype P] [DecidableEq P]
    (b : Finset X) (I : P → Finset X) (k : ℕ)
    (cap : ∀ p, (I p).card ≤ b.card)
    (room : ∀ p, b.card + (I p).card ≤ Fintype.card X)
    (obs : (P → Finset X) → O) (bits : (P → Finset X) → Fin k → Bool)
    (cut : ∀ x y, (∀ p, x p \ I p = y p \ I p) → bits x = bits y → obs x = obs y)
    (ident : ∀ x y, (∀ p, near b (I p).card (x p)) →
      (∀ p, near b (I p).card (y p)) → obs x = obs y → x = y) :
    (∏ p, (I p).card.choose ((I p).card / 2)) ≤ 2 ^ k := by
  choose F dis good using (fun p =>
    fill b (I p) ((I p).card / 2) (cap p) (room p) (Nat.div_le_self _ _))
  let L (p : P) := (I p).powersetCard ((I p).card / 2)
  let table (x : ∀ p, ↥(L p)) (p : P) := F p ∪ (x p).val
  have local_mem (x : ∀ p, ↥(L p)) (p : P) :
      (x p).val ⊆ I p ∧ (x p).val.card = (I p).card / 2 :=
    mem_powersetCard.mp (x p).property
  have ok (x : ∀ p, ↥(L p)) (p : P) : near b (I p).card (table x p) :=
    good p _ (local_mem x p).1 (local_mem x p).2
  have outside (x : ∀ p, ↥(L p)) (p : P) : table x p \ I p = F p := by
    ext i
    constructor
    · intro h
      obtain ⟨h1, h2⟩ := mem_sdiff.mp h
      exact (mem_union.mp h1).resolve_right (fun u => h2 ((local_mem x p).1 u))
    · intro h
      exact mem_sdiff.mpr ⟨mem_union_left _ h, disjoint_left.mp (dis p) h⟩
  have inside (x : ∀ p, ↥(L p)) (p : P) : table x p ∩ I p = (x p).val := by
    ext i
    constructor
    · intro h
      obtain ⟨h1, h2⟩ := mem_inter.mp h
      exact (mem_union.mp h1).resolve_left (fun f => disjoint_left.mp (dis p) f h2)
    · intro h
      exact mem_inter.mpr ⟨mem_union_right _ h, (local_mem x p).1 h⟩
  have inj : Function.Injective (fun x => bits (table x)) := by
    intro x y h
    have e := cut (table x) (table y) (fun p => (outside x p).trans (outside y p).symm) h
    have eq := ident _ _ (ok x) (ok y) e
    funext p
    apply Subtype.ext
    rw [← inside x p, eq, inside y p]
  have size := Fintype.card_le_of_injective _ inj
  rw [Fintype.card_pi, Fintype.card_fun] at size
  simpa only [L, Fintype.card_coe, card_powersetCard, Fintype.card_bool,
    Fintype.card_fin] using size

end Balance

#print axioms joint
#print axioms orbit
#print axioms fill
#print axioms middle_count
end WeightCharge
