import Std

/-!
The table comparison in sn-check-pairs. An index names an actual column
(possibly with duplicate names). Transpose the matrix to treat rows.
Splicing is checked separately for the edge-labelled grid.
-/
namespace PairsReview

variable {I J X Y I' J' X' Y' : Type}

def Onto (f : X' → X) := ∀ x, ∃ a, f a = x

def Sub (C : I → X → Prop) (i j : I) := ∀ x, C i x → C j x

-- A point outside the union of all strictly smaller columns.
def Prime (C : I → X → Prop) (i : I) :=
  ∃ x, C i x ∧ ∀ j, C j x → Sub C j i → Sub C i j

def pull (C : I → X → Prop) (d : I' → I) (p : X' → X) :=
  fun i x => C (d i) (p x)

theorem sub_iff {C : I → X → Prop} {d : I' → I} {p : X' → X}
    (hp : Onto p) {i j : I'} :
    Sub (pull C d p) i j ↔ Sub C (d i) (d j) := by
  constructor
  · intro h x
    obtain ⟨a, rfl⟩ := hp x
    exact h a
  · exact fun h a => h (p a)

theorem prime_iff {C : I → X → Prop} {d : I' → I} {p : X' → X}
    (hd : Onto d) (hp : Onto p) {i : I'} :
    Prime (pull C d p) i ↔ Prime C (d i) := by
  constructor
  · rintro ⟨a, ha, h⟩
    refine ⟨p a, ha, ?_⟩
    intro j hj sub
    obtain ⟨b, rfl⟩ := hd j
    exact (sub_iff hp).mp (h b hj ((sub_iff hp).mpr sub))
  · rintro ⟨x, hx, h⟩
    obtain ⟨a, rfl⟩ := hp x
    refine ⟨a, hx, ?_⟩
    intro j hj sub
    exact (sub_iff hp).mpr (h (d j) hj ((sub_iff hp).mp sub))

-- The two proof arguments are independent even if both children are the
-- same gate. Each covered pair can use its own sound prime product.
def Fits (L : I → X → Prop) (R : J → Y → Prop) (A : X → Y → Prop) :=
  ∀ x y, A x y → ∃ i j, Prime L i ∧ Prime R j ∧ L i x ∧ R j y ∧
    ∀ u v, L i u → R j v → A u v

theorem fits_iff {L : I → X → Prop} {R : J → Y → Prop} {A : X → Y → Prop}
    {d : I' → I} {e : J' → J} {p : X' → X} {q : Y' → Y}
    (hd : Onto d) (he : Onto e) (hp : Onto p) (hq : Onto q) :
    Fits (pull L d p) (pull R e q) (fun a b => A (p a) (q b)) ↔ Fits L R A := by
  constructor
  · intro fit x y h
    obtain ⟨a, rfl⟩ := hp x
    obtain ⟨b, rfl⟩ := hq y
    obtain ⟨i, j, li, rj, la, rb, sound⟩ := fit a b h
    refine ⟨d i, e j, (prime_iff hd hp).mp li, (prime_iff he hq).mp rj, la, rb, ?_⟩
    intro u v
    obtain ⟨s, rfl⟩ := hp u
    obtain ⟨t, rfl⟩ := hq v
    exact sound s t
  · intro fit a b h
    obtain ⟨i, j, li, rj, la, rb, sound⟩ := fit (p a) (q b) h
    obtain ⟨s, rfl⟩ := hd i
    obtain ⟨t, rfl⟩ := he j
    refine ⟨s, t, (prime_iff hd hp).mpr li, (prime_iff he hq).mpr rj, la, rb, ?_⟩
    exact fun u v => sound (p u) (q v)

#print axioms sub_iff
#print axioms prime_iff
#print axioms fits_iff

-- S ranges over a single rectangle group. A proof may expose an edge
-- on either or both sides, and different proofs may split differently.
-- High s t is the replacement guard on inside s joined to outside t.
theorem fixed_edge {S E M : Type}
    (val : S → E → Bool) (ins outs : S → E → Prop)
    (mi mo : S → M → Prop) (High : S → S → Prop)
    (seen : ∀ s e, ins s e ∨ outs s e)
    (full : ∀ s m, mi s m ∨ mo s m)
    (same : ∀ s t m, mi s m ↔ mi t m)
    (test : ∀ s t, (∀ m, mi s m ∨ mo t m) →
      ∀ e, ins s e → outs t e → val s e ≠ val t e → High s t)
    (low : ∀ s t, ¬ High s t)
    (r : S) (e : E) (rin : ins r e) (rout : outs r e) :
    ∀ s, val s e = val r e := by
  have bank (s t : S) (m : M) : mi s m ∨ mo t m :=
    (full t m).imp (same t s m).mp id
  intro s
  by_cases eq : val s e = val r e
  · exact eq
  rcases seen s e with atIn | atOut
  · exact False.elim (low s r (test s r (bank s r) e atIn rout eq))
  · exact False.elim (low r s (test r s (bank r s) e rin atOut (Ne.symm eq)))

#print axioms fixed_edge

end PairsReview
