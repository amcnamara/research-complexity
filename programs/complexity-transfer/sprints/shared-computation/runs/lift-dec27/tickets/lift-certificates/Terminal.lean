import Compress

/-! Terminal transfer for the fixed-pair restriction. Each target word
may use a different witnessing pair. Letters and pair indices are arbitrary
finite types. Density and all budgets are in integer counts. -/
namespace Posterior
open Finset
variable {I M : Type} [Fintype I] [DecidableEq I] [DecidableEq M]
variable {A : Finset (Row I M)} {B : Finset (Cells I M)} {k R E : ℕ}

lemma mem_selected {x : Row I M} {i : I} {j : M} :
    (i,j) ∈ selected x ↔ (x i).1 = j := by simp [selected]

lemma rowEq {x y : Row I M} (s : selected x = selected y)
    (d : demand x = demand y) : x = y := by
  funext i
  have fst : (x i).1 = (y i).1 := mem_selected.mp (by rw [s]; exact mem_selected.mpr rfl)
  have snd : (x i).2 = true ↔ (y i).2 = true := by
    have eq : (i,(x i).1) ∈ demand x ↔ (i,(x i).1) ∈ demand y := by rw [d]
    simpa [mem_demand,Prod.ext_iff,fst] using eq
  exact Prod.ext fst (Bool.eq_iff_iff.mpr snd)

def mask (x : Row I M) (P : Cells I M) : Row I M :=
  fun i => ((x i).1, decide ((i,(x i).1) ∈ P))

lemma demand_mask {x : Row I M} {P : Cells I M} (sub : P ⊆ selected x) :
    demand (mask x P) = P := by
  ext ⟨i,j⟩
  rw [mem_demand]
  constructor
  · intro eq
    have e : (x i).1 = j := congrArg Prod.fst eq
    have s : decide ((i,(x i).1) ∈ P) = true := congrArg Prod.snd eq
    rw [← e]
    exact of_decide_eq_true s
  · intro h
    have e := mem_selected.mp (sub h)
    simp [mask,e,h]

lemma preserve (sp : Spread A selected R) (f : Row I M → Row I M)
    (same : ∀ x, selected (f x) = selected x) (inj : Set.InjOn f ↑A) :
    Spread (A.image f) selected R := by
  intro D
  have sub : ((A.image f).filter fun x => D ⊆ selected x) ⊆
      (A.filter fun x => D ⊆ selected x).image f := by
    intro y hy
    obtain ⟨ya,yD⟩ := mem_filter.mp hy
    obtain ⟨x,hx,rfl⟩ := mem_image.mp ya
    exact mem_image_of_mem _ (mem_filter.mpr ⟨hx,by simpa [same] using yD⟩)
  rw [card_image_iff.mpr inj]
  exact (Nat.mul_le_mul_right _ ((card_le_card sub).trans card_image_le)).trans (sp D)

lemma unsigned [Fintype M] (avoid : ∀ W ∈ B, ∀ x ∈ A, W ∩ selected x ≠ demand x) :
    ∃ C : Finset (Cells I M), C.card = B.card ∧ ∃ g : Row I M → Row I M, Set.InjOn g ↑A ∧
      (∀ x, selected (g x) = selected x) ∧
      (∀ W ∈ C, ∀ y ∈ A.image g, ¬ demand y ⊆ W) := by
  obtain ⟨C,card,le,down⟩ := compress B
  obtain ⟨f,ok⟩ := renameMissing le
  let g := fun x => mask x (f (selected x) (demand x))
  have old (x) (hx : x ∈ A) : demand x ∈ unused B (selected x) := by
    refine mem_sdiff.mpr ⟨mem_powerset.mpr (forgetSign x),?_⟩
    intro h
    obtain ⟨W,hw,eq⟩ := mem_image.mp h
    exact avoid W hw x hx eq
  have new (x) (hx : x ∈ A) := (ok (selected x)).1 _ (old x hx)
  have val (x) (hx : x ∈ A) : demand (g x) = f (selected x) (demand x) :=
    demand_mask (mem_powerset.mp (mem_sdiff.mp (new x hx)).1)
  have same (x) : selected (g x) = selected x := rfl
  refine ⟨C,card,g,?_,same,?_⟩
  · intro x hx y hy eq
    have s := congrArg selected eq
    rw [same,same] at s
    have hh := congrArg demand eq
    rw [val x hx,val y hy,← s] at hh
    have yd : demand y ∈ unused B (selected x) := by rw [s]; exact old y hy
    exact rowEq s ((ok _).2 (old x hx) yd hh)
  · intro W hw y hy sub
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
    apply (mem_sdiff.mp (new x hx)).2
    refine mem_image.mpr ⟨_,down W hw _ sub,?_⟩
    have ss := forgetSign (g x)
    rw [same] at ss
    exact (inter_eq_left.mpr ss).trans (val x hx)

def shift (z : I → Bool) (x : Row I M) : Row I M :=
  fun i => ((x i).1, (x i).2 != z i)

def read (x : Row I M) (W : Cells I M) : I → Bool :=
  fun i => decide ((i,(x i).1) ∈ W) != (x i).2

omit [Fintype I] [DecidableEq I] [DecidableEq M] in
lemma shiftInj (z : I → Bool) : Function.Injective (shift (M := M) z) := by
  have twice (x : Row I M) : shift z (shift z x) = x := by
    funext i
    cases hx : x i with
    | mk a b => cases b <;> cases hz : z i <;> simp [shift,hx,hz]
  exact Function.LeftInverse.injective (g := shift z) twice

lemma attains {z : I → Bool} {x : Row I M} {W : Cells I M}
    (h : W ∩ selected (shift z x) = demand (shift z x)) : read x W = z := by
  funext i
  have eq : (i,(x i).1) ∈ W ↔ shift z x i = ((x i).1,true) := by
    rw [← mem_demand,← h,mem_inter]
    have inS : (i,(x i).1) ∈ selected (shift z x) := mem_selected.mpr rfl
    simp [inS]
  cases hx : x i with
  | mk a b =>
    cases b <;> cases hz : z i <;> by_cases e : (i,a) ∈ W <;>
      simp [shift,read,hx,hz,e] at eq ⊢

variable [Fintype M]

/-- If a fixed z is missed throughout A × B, the column mass is
at most 3/(4E). The first sample's allowance is 1/(2E). -/
theorem terminal (z : I → Bool) (miss : ∀ W ∈ B, ∀ x ∈ A, read x W ≠ z)
    (small : Small I M k R E) (sp : Spread A selected (2*R)) (an : A.Nonempty)
    (big : 16 ≤ Fintype.card M) (budget : 4*E * Fintype.card (Row I M) ≤ 2^k * A.card) :
    4*E * B.card ≤ 3 * 2^Fintype.card (I × M) := by
  have avoid : ∀ W ∈ B, ∀ y ∈ A.image (shift z), W ∩ selected y ≠ demand y := by
    intro W hw y hy
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
    exact fun h => miss W hw x hx (attains h)
  obtain ⟨C,c,g,inj,same,no⟩ := unsigned avoid
  have sp' := preserve sp (shift z) (fun _ => rfl) (shiftInj z).injOn
  rw [← c]
  apply positive no small (preserve sp' g same inj) ((an.image _).image _) big
  rw [card_image_iff.mpr inj,card_image_of_injective _ (shiftInj z)]
  exact budget

/-- The actual parameters from the DAG simulation. The inequalities
on the two sides are non-strict. No nonemptiness of I is needed. -/
theorem fullImage {t d : ℕ} (big : 16 ≤ Fintype.card M)
    (small : Small I M (9*t+4*d+10) R (2^(9*t+3*d+6)))
    (sp : Spread A selected (2*R))
    (rows : Fintype.card (Row I M) ≤ 2^(d+2) * A.card)
    (cols : 2^Fintype.card (I × M) ≤ 2^(9*t+3*d+6) * B.card) :
    ∀ z : I → Bool, ∃ x ∈ A, ∃ W ∈ B, read x W = z := by
  have m : Nonempty M := Fintype.card_pos_iff.mp (by omega)
  have an : A.Nonempty := by
    have h := (Fintype.card_pos (α := Row I M)).trans_le rows
    by_contra empty
    rw [not_nonempty_iff_eq_empty.mp empty] at h
    simp at h
  have cost : 4*2^(9*t+3*d+6) * Fintype.card (Row I M) ≤
      2^(9*t+4*d+10) * A.card := by
    apply le_trans (Nat.mul_le_mul_left _ rows)
    rw [← mul_assoc,show (4:ℕ)=2^2 from rfl,← pow_add,← pow_add]
    rw [show 2+(9*t+3*d+6)+(d+2) = 9*t+4*d+10 by omega]
    norm_num
  intro z
  apply Classical.byContradiction
  intro hn
  have forbidden := terminal z (B := B) (fun W hw x hx eq => hn ⟨x,hx,W,hw,eq⟩)
    small sp an big cost
  have p : 0 < 2^Fintype.card (I × M) := by positivity
  linarith only [p,cols,forbidden]

#print axioms terminal
#print axioms fullImage
end Posterior
