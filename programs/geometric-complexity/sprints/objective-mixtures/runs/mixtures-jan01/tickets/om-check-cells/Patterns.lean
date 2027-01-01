import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! A common cell detects the pattern even when different decompositions
of its prices have disjoint supports. -/
namespace CellReview
open Finset
open scoped Classical

variable {V : Type*}
abbrev Literal (V : Type*) := Option V × Bool
abbrev Triple (V : Type*) := Fin 3 → Literal V

def readBit (x : V → Bool) (l : Literal V) : Bool :=
  (l.1.elim false x) ^^ l.2

def mono (e : Triple V) (x : V → Bool) : Prop :=
  ∃ b, ∀ j, readBit x (e j) = b

def word (v : Fin 3 → V) (s : Fin 3 → Bool) : Triple V := fun i => (some (v i),s i)

private lemma shift (a b c u t : Bool) (hu : (a ^^ u) = b) (ht : (a ^^ t) = c) :
    t = (u ^^ (b ^^ c)) := by
  subst b c
  cases a <;> cases u <;> cases t <;> rfl

/-- Nonempty support contained in the support of one genuine pattern
forces the very same signed slots, up to permutation and global reversal. -/
theorem display (v : Fin 3 → V) (s : Fin 3 → Bool) (e : Triple V)
    (hv : Function.Injective v) (live : ∃ x, mono e x)
    (sub : ∀ x, mono e x → mono (word v s) x) :
    ∃ (f : Fin 3 → Fin 3) (flip : Bool), Function.Bijective f ∧
      ∀ i, e (f i) = (some (v i), s i ^^ flip) := by
  classical
  obtain ⟨x,he⟩ := live
  obtain ⟨b,hb⟩ := sub x he
  obtain ⟨c,hc⟩ := he
  have contains (i : Fin 3) : ∃ j, (e j).1 = some (v i) := by
    by_contra! miss
    let y (w : V) := if w = v i then !(x w) else x w
    have hy : mono e y := by
      refine ⟨c,fun j => ?_⟩
      rw [← hc j]
      have h := miss j
      unfold readBit
      cases eq : (e j).1 with
      | none => rfl
      | some u =>
        have ne : u ≠ v i := fun a => h (eq.trans (congrArg some a))
        simp [y,ne]
    obtain ⟨d,hd⟩ := sub y hy
    let j : Fin 3 := if i = 0 then 1 else 0
    have ji : j ≠ i := by unfold j; split <;> omega
    have diff : v j ≠ v i := hv.ne ji
    have same : d = b := by
      rw [← hd j,← hb j]
      simp [word,readBit,y,diff]
    have h := (hd i).trans (same.trans (hb i).symm)
    simp [word,readBit,y] at h
  choose f hf using contains
  have inj : Function.Injective f := by
    intro i j hij
    apply hv
    exact Option.some.inj ((hf i).symm.trans ((congrArg (fun t => (e t).1) hij).trans (hf j)))
  refine ⟨f,b ^^ c,⟨inj,Finite.surjective_of_injective inj⟩,fun i => ?_⟩
  have hit := hc (f i)
  rw [readBit,hf i] at hit
  exact Prod.ext (hf i) (shift (x (v i)) b c (s i) (e (f i)).2 (hb i) hit)

lemma same_support (v : Fin 3 → V) (s : Fin 3 → Bool) (e : Triple V)
    (hv : Function.Injective v) (live : ∃ x, mono e x)
    (sub : ∀ x, mono e x → mono (word v s) x) :
    mono e = mono (word v s) := by
  obtain ⟨f,d,bij,hf⟩ := display v s e hv live sub
  funext x
  exact propext ⟨sub x,fun ⟨c,hc⟩ => by
    refine ⟨c ^^ d, fun j => ?_⟩
    obtain ⟨i,rfl⟩ := bij.2 j
    rw [hf i,←hc i]
    exact (Bool.xor_assoc (x (v i)) (s i) d).symm⟩

/-- E indexes the pure contacts of one vertex. For each represented
pattern the same price is decomposed over E, giving the profile equation.
Arbitrarily small positive displayed mass is allowed. -/
theorem count {P E : Type*} [Fintype P] [Fintype E]
    (v : P → Fin 3 → V) (s : P → Fin 3 → Bool)
    (distinct : ∀ p, Function.Injective (v p))
    (separate : Function.Injective (fun p => mono (word (v p) (s p))))
    (e : E → Triple V) (w : P → E → ℝ) (m : P → ℝ)
    (nonneg : ∀ p i, 0 ≤ w p i) (positive : ∀ p, 0 < m p)
    (profile : ∀ p x, (∑ i, if mono (e i) x then w p i else 0) =
      if mono (word (v p) (s p)) x then m p else 0) :
    Fintype.card P ≤ Fintype.card E := by
  have each (p : P) : ∃ i, mono (e i) = mono (word (v p) (s p)) := by
    let x (a : V) := if h : ∃ i, v p i = a then s p h.choose else false
    have active : mono (word (v p) (s p)) x := by
      refine ⟨false,fun j => ?_⟩
      have hit : ∃ i, v p i = v p j := ⟨j,rfl⟩
      have hj := distinct p hit.choose_spec
      change (x (v p j) ^^ s p j) = false
      simp [x,hit,hj]
    have mass := profile p x
    rw [if_pos active] at mass
    obtain ⟨i,_,hi⟩ := exists_ne_zero_of_sum_ne_zero (mass ▸ (positive p).ne' :
      (∑ i, if mono (e i) x then w p i else 0) ≠ 0)
    have on : mono (e i) x := by by_contra h; simp [h] at hi
    rw [if_pos on] at hi
    refine ⟨i,same_support _ _ _ (distinct p) ⟨x,on⟩ ?_⟩
    intro y hy
    by_contra h
    have absent := profile p y
    rw [if_neg h] at absent
    have vanish := (sum_eq_zero_iff_of_nonneg (fun j _ => by
      split
      · exact nonneg p j
      · exact le_rfl)).mp absent i (mem_univ _)
    rw [if_pos hy] at vanish
    exact hi vanish
  choose f hf using each
  exact Fintype.card_le_of_injective f (fun p q h =>
    separate ((hf p).symm.trans ((congrArg (fun i => mono (e i)) h).trans (hf q))))

#print axioms display
#print axioms same_support
#print axioms count

end CellReview
