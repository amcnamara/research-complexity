import Std

namespace Assembly

-- X contains the dedicated copies and padding. Each pool has a point
-- for every possible target word and index of an outgoing request.
abbrev P (W I X : Type) := X ⊕ Fin 3 × W × I

variable {W I X C : Type}

def kind (extra : X → W) : P W I X → W
  | .inl x => extra x
  | .inr (_, w, _) => w

def layer : P W I X → Fin 4
  | .inl _ => 3
  | .inr (j, _, _) => j.castSucc

def shift : Fin 4 → Fin 3
  | 0 => 1
  | 1 => 2
  | 2 => 0
  | 3 => 0

def dest (x : P W I X) (w : W) (i : I) : P W I X :=
  .inr (shift (layer x), w, i)

theorem noReturn : ∀ j, (shift j).castSucc ≠ j ∧
    (shift (shift j).castSucc).castSucc ≠ j := by decide

theorem fresh (x : P W I X) (w : W) (i : I) : x ≠ dest x w i := by
  intro eq
  exact (noReturn (layer x)).1 (congrArg layer eq.symm)

variable (extra : X → W) (legal : W → W → Bool → Prop)
  (demand : P W I X → I → Prop) (give : W → W → Bool → I → Prop)

-- Simultaneously build a symmetric graph for the requests left over
-- after rows to exceptional points are fixed.
theorem route
    (sym : ∀ w v b, legal w v b → legal v w b)
    (allowed : ∀ w v, ∃ b, legal w v b)
    (available : ∀ x i, demand x i →
      ∃ v b, legal (kind extra x) v b ∧ give (kind extra x) v b i) :
    ∃ E : P W I X → P W I X → Bool,
      (∀ x, E x x = false) ∧ (∀ x y, E x y = E y x) ∧
      (∀ x y, x ≠ y → legal (kind extra x) (kind extra y) (E x y)) ∧
      ∀ x i, demand x i →
        ∃ y, x ≠ y ∧ give (kind extra x) (kind extra y) (E x y) i := by
  classical
  have choose : ∀ x i, ∃ v, ∃ b, demand x i →
      legal (kind extra x) v b ∧ give (kind extra x) v b i := by
    intro x i
    by_cases due : demand x i
    · obtain ⟨v, b, ok⟩ := available x i due
      exact ⟨v, b, fun _ => ok⟩
    · exact ⟨kind extra x, false, fun h => (due h).elim⟩
  let v := fun x i => (choose x i).choose
  let bit := fun x i => (choose x i).choose_spec.choose
  have use : ∀ x i, demand x i →
      legal (kind extra x) (v x i) (bit x i) ∧ give (kind extra x) (v x i) (bit x i) i :=
    fun x i => (choose x i).choose_spec.choose_spec
  let want := fun x y b => ∃ i, demand x i ∧ y = dest x (v x i) i ∧ bit x i = b
  have unique {x y b c} (h : want x y b) (h' : want x y c) : b = c := by
    obtain ⟨i, _, eq, rfl⟩ := h
    obtain ⟨j, _, eq', rfl⟩ := h'
    have same : i = j := by
      have eqd := eq.symm.trans eq'
      simp only [dest, Sum.inr.injEq, Prod.mk.injEq] at eqd
      exact eqd.2.2
    rw [same]
  have directed {x y b c} (h : want x y b) (h' : want y x c) : False := by
    obtain ⟨i, _, eq, _⟩ := h
    obtain ⟨j, _, eq', _⟩ := h'
    apply (noReturn (layer x)).2
    have a : layer y = (shift (layer x)).castSucc := congrArg layer eq
    have z : layer x = (shift (layer y)).castSucc := congrArg layer eq'
    rw [← a, ← z]
  let fits := fun x y b =>
    legal (kind extra x) (kind extra y) b ∧
    (∀ c, want x y c → c = b) ∧ (∀ c, want y x c → c = b)
  have flip {x y b} (h : fits x y b) : fits y x b :=
    ⟨sym _ _ _ h.1, h.2.2, h.2.1⟩
  have asked {x y b} (h : want x y b) : fits x y b := by
    refine ⟨?_, fun _ w => unique w h, fun _ w => (directed h w).elim⟩
    obtain ⟨i, due, rfl, rfl⟩ := h
    exact (use x i due).1
  have possible (x y) : ∃ b, fits x y b := by
    by_cases xy : ∃ b, want x y b
    · obtain ⟨b, w⟩ := xy
      exact ⟨b, asked w⟩
    by_cases yx : ∃ b, want y x b
    · obtain ⟨b, w⟩ := yx
      exact ⟨b, flip (asked w)⟩
    obtain ⟨b, h⟩ := allowed (kind extra x) (kind extra y)
    exact ⟨b, h, fun c w => (xy ⟨c, w⟩).elim, fun c w => (yx ⟨c, w⟩).elim⟩
  let edge := fun x y => if x ≠ y ∧ fits x y true then true else false
  have used (x y) (diff : x ≠ y) : fits x y (edge x y) := by
    unfold edge
    split
    · next h => exact h.2
    · next h =>
      obtain ⟨b, f⟩ := possible x y
      cases b
      · exact f
      · exact (h ⟨diff, f⟩).elim
  refine ⟨edge, fun x => by simp [edge], ?_, fun x y d => (used x y d).1, ?_⟩
  · intro x y
    have eq : (x ≠ y ∧ fits x y true) ↔ (y ≠ x ∧ fits y x true) :=
      ⟨fun h => ⟨Ne.symm h.1, flip h.2⟩, fun h => ⟨Ne.symm h.1, flip h.2⟩⟩
    simp only [edge, eq]
  · intro x i due
    have d := fresh x (v x i) i
    have w : want x (dest x (v x i) i) (bit x i) := ⟨i, due, rfl, rfl⟩
    refine ⟨_, d, ?_⟩
    rw [← (used _ _ d).2.1 _ w]
    exact (use x i due).2

-- The exceptional graph is fixed. The legality of its internal pairs,
-- diagonal conditions and previously covered needs are checked separately.
variable (legalRow : W → C → Bool → Prop) (rowGives : W → C → Bool → I → Prop)
    (need : W → I → Prop) (unpaid : C → I → Prop) (toC : C → W → Bool → I → Prop)

def valid (w : W) (r : C → Bool) :=
  (∀ c, legalRow w c (r c)) ∧
  ∀ i, need w i → (∃ c, rowGives w c (r c) i) ∨ ∃ v b, legal w v b ∧ give w v b i

def join (old : C → C → Bool) (r : P W I X → C → Bool) (e : P W I X → P W I X → Bool) :
    C ⊕ P W I X → C ⊕ P W I X → Bool
  | .inl c, .inl d => old c d
  | .inl c, .inr x => r x c
  | .inr x, .inl c => r x c
  | .inr x, .inr y => e x y

-- One graph simultaneously satisfies the requests in both directions.
-- All variables of type W here range over the surviving set.
theorem assemble
    (old : C → C → Bool) (simple : ∀ c, old c c = false)
    (symmetric : ∀ c d, old c d = old d c)
    (sym : ∀ w v b, legal w v b → legal v w b)
    (allowed : ∀ w v, ∃ b, legal w v b)
    (pool : ∀ w, ∃ r, valid legal give legalRow rowGives need w r)
    (special : X → C → Bool)
    (extraOK : ∀ x, valid legal give legalRow rowGives need (extra x) (special x))
    (dedicated : ∀ c i, unpaid c i → ∃ x, toC c (extra x) (special x c) i) :
    ∃ E : C ⊕ P W I X → C ⊕ P W I X → Bool,
      (∀ x, E x x = false) ∧ (∀ x y, E x y = E y x) ∧
      (∀ c d, E (.inl c) (.inl d) = old c d) ∧
      (∀ x c, legalRow (kind extra x) c (E (.inr x) (.inl c))) ∧
      (∀ x y, x ≠ y → legal (kind extra x) (kind extra y) (E (.inr x) (.inr y))) ∧
      (∀ c i, unpaid c i → ∃ x, toC c (kind extra x) (E (.inl c) (.inr x)) i) ∧
      ∀ x i, need (kind extra x) i →
        (∃ c, rowGives (kind extra x) c (E (.inr x) (.inl c)) i) ∨
        ∃ y, x ≠ y ∧ give (kind extra x) (kind extra y) (E (.inr x) (.inr y)) i := by
  classical
  let r : P W I X → C → Bool := Sum.elim special (fun t => (pool t.2.1).choose)
  have rows (x : P W I X) : valid legal give legalRow rowGives need (kind extra x) (r x) := by
    cases x with
    | inl a => exact extraOK a
    | inr p => exact (pool p.2.1).choose_spec
  let due := fun x i => need (kind extra x) i ∧ ¬∃ c, rowGives (kind extra x) c (r x c) i
  obtain ⟨e, loop, flip, safe, served⟩ :=
    route extra legal due give sym allowed
      (fun x i h => ((rows x).2 i h.1).resolve_left h.2)
  refine ⟨join old r e, ?_, ?_, fun _ _ => rfl, fun x c => (rows x).1 c, safe, ?_, ?_⟩
  · intro x
    cases x
    · exact simple _
    · exact loop _
  · intro x y
    cases x <;> cases y
    · exact symmetric _ _
    · rfl
    · rfl
    · exact flip _ _
  · intro c i h
    obtain ⟨x, hx⟩ := dedicated c i h
    exact ⟨.inl x, hx⟩
  · intro x i h
    by_cases covered : ∃ c, rowGives (kind extra x) c (r x c) i
    · exact .inl covered
    · exact .inr (served x i ⟨h, covered⟩)

#print axioms route
#print axioms assemble
end Assembly
