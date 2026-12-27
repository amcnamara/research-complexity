import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.ModEq

/- An event marks an offset of a word. At the offset replace a block by
   a forbidden extension, keeping the rest of the word. No represented
   word may have the resulting prefix through the replacement block. -/
namespace MissingPrefix

abbrev Word (n : ℕ) := Fin n → Bool

theorem count {E : Type} [Fintype E] {n w : ℕ} (hw : 0 < w)
    (src dst : E → Word n) (pos : E → ℕ)
    (fits : ∀ e, pos e + w ≤ n)
    (unique : Function.Injective (fun e => (src e, pos e)))
    (outside : ∀ e (i : Fin n), i.val < pos e ∨ pos e + w ≤ i.val → src e i = dst e i)
    (absent : ∀ e f, ¬∀ i : Fin n, i.val < pos e + w → src f i = dst e i) :
    Fintype.card E ≤ 2^n * w * 2^w := by
  let saved (e : E) (a : Fin w) := src e ⟨pos e + a.val, by
    have := fits e
    omega⟩
  let code (e : E) : (Word n × Fin w) × Word w :=
    ((dst e, ⟨pos e % w, Nat.mod_lt _ hw⟩), saved e)
  -- Equal residues separate distinct offsets by at least one whole block.
  have order (e f : E) (same : dst e = dst f) (r : pos e % w = pos f % w) :
      pos f ≤ pos e := by
    by_contra! h
    have div : w ∣ pos f - pos e := (Nat.modEq_iff_dvd' h.le).mp r
    have gap := Nat.le_of_dvd (by omega : 0 < pos f - pos e) div
    apply absent e f
    intro i hi
    rw [outside f i (Or.inl (by omega)), same]
  have inj : Function.Injective code := by
    intro e f h
    have same : dst e = dst f := congrArg (fun p => p.1.1) h
    have r : pos e % w = pos f % w := congrArg (fun p => p.1.2.val) h
    have identical := le_antisymm (order f e same.symm r.symm) (order e f same r)
    apply unique
    refine Prod.ext ?_ identical
    change src e = src f
    funext i
    by_cases hout : i.val < pos e ∨ pos e + w ≤ i.val
    · rw [outside e i hout, outside f i (by omega), same]
    · let a : Fin w := ⟨i.val - pos e, by omega⟩
      have keep : saved e = saved f := congrArg Prod.snd h
      have restore (g : E) (hg : pos g = pos e) : saved g a = src g i := by
        unfold saved
        apply congrArg (src g)
        apply Fin.ext
        simp only [a]
        omega
      exact (restore e rfl).symm.trans ((congrFun keep a).trans (restore f identical.symm))
  simpa only [Word, Fintype.card_prod, Fintype.card_fun, Fintype.card_bool,
    Fintype.card_fin] using Fintype.card_le_of_injective code inj

#print axioms count

end MissingPrefix
