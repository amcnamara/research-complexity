import Columns

/- Four freely delimited messages and an arbitrary private decoder.
   One record fixes a first pair of messages, a third class and one
   last symbol. Only one reference permutation supplies successor words. -/
namespace FourRecord

variable {S P A B C D : Type}

structure Protocol (S P A B C D : Type) where
  first : S → A
  reply : P → A → B
  third : S → A → B → C
  last : P → A → B → C → D
  read : S → A → B → C → D → Bool

def output (p : Protocol S P A B C D) (s : S) (t : P) :=
  let a := p.first s
  let b := p.reply t a
  let c := p.third s a b
  p.read s a b c (p.last t a b c)

theorem same (p : Protocol S P A B C D) (s : S) (t : P)
    (a : A) (b : B) (c : C) (d : D)
    (h1 : p.first s = a) (h2 : p.reply t a = b)
    (h3 : p.third s a b = c) (h4 : p.last t a b c = d) :
    output p s t = p.read s a b c d := by
  simp [output,h1,h2,h3,h4]

variable {I : Type} [Fintype I] [DecidableEq I]

/-- Agreement with the reference is needed only on its own chosen inputs.
    For another permutation the hypothesis concerns only a failed match.
    The decoder is entirely free on every other crossed input. -/
theorem count (p : Protocol S P A B C D)
    (V : Finset (I → Bool)) (F : Finset (Equiv.Perm I))
    (ref : ↥F) (word : ↥V → S) (target : ↥F → P)
    (a : A) (b : B) (c : C) (d : D)
    (h1 : ∀ x, p.first (word x) = a)
    (h2 : ∀ t, p.reply (target t) a = b)
    (h3 : ∀ x, p.third (word x) a b = c)
    (h4 : ∀ t, p.last (target t) a b c = d)
    (red : ∀ x, output p (word x) (target ref) = true)
    (blue : ∀ x t, (∃ i, x.val (ref.val i) ≠ x.val (t.val i)) →
       output p (word x) (target t) = false) :
    ∃ u : ℕ, V.card ≤ 2^u ∧ F.card ≤ Fintype.card I ^ (Fintype.card I - u) := by
  have hit (x : ↥V) (t : ↥F) (i : I) : x.val (ref.val i) = x.val (t.val i) := by
    by_contra ne
    have R := red x
    have L := blue x t ⟨i,ne⟩
    rw [same p _ _ a b c d (h1 x) (h2 ref) (h3 x) (h4 ref)] at R
    rw [same p _ _ a b c d (h1 x) (h2 t) (h3 x) (h4 t),R] at L
    contradiction
  apply Columns.multiplicity
  intro u hu v hv x i
  exact (hit x ⟨u,hu⟩ i).symm.trans (hit x ⟨v,hv⟩ i)

#print axioms same
#print axioms count
end FourRecord
