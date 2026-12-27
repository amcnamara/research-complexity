import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Pi

/-!
One accepted parent can have a large fiber at every individual period,
even when recording its entire sequence of states would lose too much.
The probability space and the pair of boundary labels are explicit.
-/
namespace CarryCuts
open Finset
open scoped Classical
noncomputable section
variable {D Q : Type} [Fintype D] [Fintype Q] {r t : ℕ}

def fiber (A : Finset D) (L : Fin r → D → Q) (i : Fin r) (q : Q) :=
  A.filter fun x => L i x = q

omit [Fintype D] [Fintype Q] in
theorem memFiber (A : Finset D) (L : Fin r → D → Q) (i : Fin r) (q : Q) (x : D) :
    x ∈ fiber A L i q ↔ x ∈ A ∧ L i x = q := mem_filter

omit [Fintype D] in
theorem oneParent (A : Finset D) (L : Fin r → D → Q)
    (large : r * Fintype.card Q * t < A.card) :
    ∃ x ∈ A, ∀ i, t ≤ (fiber A L i (L i x)).card := by
  let small (i : Fin r) (q : Q) :=
    if (fiber A L i q).card < t then fiber A L i q else ∅
  let blocked (i : Fin r) := univ.biUnion (small i)
  have le (i : Fin r) : (blocked i).card ≤ Fintype.card Q * t := by
    rw [← card_univ]
    apply card_biUnion_le_card_mul
    intro q _
    unfold small
    split
    · omega
    simp
  have all := card_biUnion_le_card_mul univ blocked (Fintype.card Q * t) (fun i _ => le i)
  rw [card_univ,Fintype.card_fin,← mul_assoc] at all
  have ex : ∃ x ∈ A, x ∉ univ.biUnion blocked := by
    by_contra! h
    exact not_le_of_gt (lt_of_le_of_lt all large) (card_le_card h)
  obtain ⟨x,hx,out⟩ := ex
  refine ⟨x,hx, fun i => le_of_not_gt fun h => out ?_⟩
  apply mem_biUnion.mpr
  refine ⟨i,mem_univ _, mem_biUnion.mpr ⟨L i x,mem_univ _,?_⟩⟩
  simp only [small,if_pos h,memFiber]
  exact ⟨hx,trivial⟩

structure Layers (D Q : Type) (r : ℕ) where
  start : Q
  trans : Fin r → D → Q → Q
  final : Q → Prop

def accepts (M : Layers D Q r) (x : Fin r → D) :=
  ∃ v : ℕ → Q, v 0 = M.start ∧ M.final (v r) ∧
    ∀ i : Fin r, M.trans i (x i) (v i.val) = v (i.val+1)

def parents (M : Layers D Q r) := univ.filter fun x => accepts M (fun _ => x)
def words (M : Layers D Q r) := univ.filter (accepts M)

theorem periodCount (M : Layers D Q r)
    (large : r * (Fintype.card Q)^2 * t < (parents M).card) :
    t^r ≤ (words M).card := by
  let v (x : D) := if h : accepts M (fun _ => x) then h.choose else (fun _ => M.start)
  have run (x : D) (hx : x ∈ parents M) :
      v x 0 = M.start ∧ M.final (v x r) ∧
        ∀ i : Fin r, M.trans i x (v x i.val) = v x (i.val+1) := by
    have h := (mem_filter.mp hx).2
    simpa only [v,dif_pos h] using h.choose_spec
  let L (i : Fin r) (x : D) := (v x i.val,v x (i.val+1))
  rw [sq,← Fintype.card_prod] at large
  obtain ⟨x,hx,many⟩ := oneParent (parents M) L large
  let pool (i : Fin r) := fiber (parents M) L i (L i x)
  have sub : Fintype.piFinset pool ⊆ words M := by
    intro y hy
    refine mem_filter.mpr ⟨mem_univ _,v x,(run x hx).1,(run x hx).2.1,?_⟩
    intro i
    obtain ⟨hi,eq⟩ := (memFiber (parents M) L i (L i x) (y i)).mp (Fintype.mem_piFinset.mp hy i)
    have left : v (y i) i.val = v x i.val := congrArg Prod.fst eq
    have right : v (y i) (i.val+1) = v x (i.val+1) := congrArg Prod.snd eq
    rw [← left,← right]
    exact (run _ hi).2.2 i
  apply le_trans _ (card_le_card sub)
  rw [Fintype.card_piFinset]
  have lower : ∏ _i : Fin r, t ≤ ∏ i, (pool i).card :=
    prod_le_prod (fun _ _ => Nat.zero_le _) (fun i _ => many i)
  simpa using lower

end
end CarryCuts
#print axioms CarryCuts.oneParent
#print axioms CarryCuts.periodCount
