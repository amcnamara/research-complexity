import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

/-!
Simultaneous grouping of owners for many unrelated queries. Slots of one
query may have repeated owners. A different exceptional set of at most k
owners is allowed for each pair (query, color).
-/

namespace AffineGrouping

open Finset

variable {P U C Q : Type*} [DecidableEq P] [DecidableEq C] [Fintype U]

/-- If even deleting any k owners leaves at least d slots, encode k+1
successive choices of distinct owners by their slots. -/
theorem slot_choices (w : U → P) (f : P → C) (c : C) (k d : ℕ)
    (rich : ∀ s : Finset P, #s ≤ k → d ≤ #{u | f (w u) = c ∧ w u ∉ s})
    (n : ℕ) (hn : n ≤ k + 1) :
    ∃ g : (Fin n → Fin d) → (Fin n → U), Function.Injective g ∧
      ∀ x, Function.Injective (w ∘ g x) ∧ ∀ i, f (w (g x i)) = c := by
  classical
  induction n with
  | zero =>
    refine ⟨fun _ => Fin.elim0, fun x y _ => Subsingleton.elim x y, ?_⟩
    exact fun _ => ⟨fun i => Fin.elim0 i, fun i => Fin.elim0 i⟩
  | succ n ih =>
    obtain ⟨g, hg, hslots⟩ := ih (by omega)
    let used (x : Fin n → Fin d) := univ.image (w ∘ g x)
    let avail (x : Fin n → Fin d) := univ.filter fun u => f (w u) = c ∧ w u ∉ used x
    have choices : ∀ x, Nonempty (Fin d ↪ ↥(avail x)) := by
      intro x
      apply Function.Embedding.nonempty_of_card_le
      rw [Fintype.card_fin, Fintype.card_coe]
      apply rich
      exact card_image_le.trans (by simpa using Nat.le_of_succ_le_succ hn)
    let pick := fun x => Classical.choice (choices x)
    let put (x : Fin d × (Fin n → Fin d)) : Fin (n+1) → U :=
      Fin.cons (pick x.2 x.1).val (g x.2)
    have hput : Function.Injective put := by
      rintro ⟨a,x⟩ ⟨b,y⟩ he
      have h := Fin.cons_inj.mp he
      dsimp at h
      obtain rfl := hg h.2
      have heq : a = b := (pick x).injective (Subtype.ext h.1)
      rw [heq]
    refine ⟨put ∘ (Fin.consEquiv (fun _ : Fin (n+1) => Fin d)).symm,
      hput.comp (Equiv.injective _), ?_⟩
    intro y
    let z := (Fin.consEquiv (fun _ : Fin (n+1) => Fin d)).symm y
    change Function.Injective (w ∘ put z) ∧ ∀ i, f (w (put z i)) = c
    have hmem := (mem_filter.mp (pick z.2 z.1).property).2
    constructor
    · have hw : w ∘ put z = Fin.cons (w (pick z.2 z.1).val) (w ∘ g z.2) := by
        funext i
        cases i using Fin.cases <;> simp [put]
      rw [hw, Fin.cons_injective_iff]
      refine ⟨?_, (hslots z.2).1⟩
      rintro ⟨i,hi⟩
      exact hmem.2 (mem_image.mpr ⟨i, mem_univ i, hi⟩)
    · intro i
      cases i using Fin.cases with
      | zero => exact hmem.1
      | succ j => simpa [put] using (hslots z.2).2 j

variable [Fintype P] [Fintype C] [Nonempty C] [Fintype Q]

/-- All queries admit the same coloring. The cost of naming the color of
a bad tuple is paid once, even though k+1 owner colors are overwritten. -/
theorem grouping (w : Q → U → P) (k d : ℕ)
    (small : Fintype.card Q * Fintype.card U ^ (k+1) <
      Fintype.card C ^ k * d ^ (k+1)) :
    ∃ f : P → C, ∀ q c, ∃ s : Finset P, #s ≤ k ∧
      #{u | f (w q u) = c ∧ w q u ∉ s} < d := by
  classical
  by_contra! h
  choose q c hr using h
  choose g hg hs using fun f => slot_choices (w (q f)) f (c f) k d (hr f) (k+1) le_rfl
  let n := k+1
  let write (z : (P → C) × (Fin n → Fin d) × (Fin n → C)) :=
    (q z.1, c z.1, g z.1 z.2.1, Function.extend (w (q z.1) ∘ g z.1 z.2.1) z.2.2 z.1)
  have hi : Function.Injective write := by
    rintro ⟨f,x,u⟩ ⟨f',x',u'⟩ he
    simp only [write, Prod.mk.injEq] at he
    obtain ⟨hq,hc,hx,hw⟩ := he
    have hf : f = f' := by
      funext p
      by_cases hmem : ∃ i, (w (q f) ∘ g f x) i = p
      · obtain ⟨i,rfl⟩ := hmem
        rw [Function.comp_apply, (hs f x).2 i, hq, hx, (hs f' x').2 i, hc]
      · have hmem' := hmem
        rw [hq, hx] at hmem'
        have he' := congrFun hw p
        rwa [Function.extend_apply' _ _ _ hmem, Function.extend_apply' _ _ _ hmem'] at he'
    subst f'
    obtain rfl := hg f hx
    have hu : u = u' := by
      funext i
      have hh := congrFun hw ((w (q f) ∘ g f x) i)
      rwa [(hs f x).1.extend_apply, (hs f x).1.extend_apply] at hh
    rw [hu]
  have hcard := Fintype.card_le_of_injective _ hi
  simp only [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin] at hcard
  apply (not_lt_of_ge hcard)
  have hp := Nat.mul_lt_mul_of_pos_left small (Fintype.card_pos (α := C))
  have ht := Nat.mul_lt_mul_of_pos_left hp (Nat.pow_pos (n := Fintype.card P)
    (Fintype.card_pos (α := C)))
  dsimp [n]
  convert ht using 1 <;> ring

#print axioms slot_choices
#print axioms grouping

end AffineGrouping
