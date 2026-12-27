import Std

/- One slot is an edited cell or a gap with an immutable word. A trace
   lists the slot of each action in spatial numbering, with entry and
   exit ports. It can concatenate any number of visits. Adjacency of
   live slots is preserved by the empty flags. -/
namespace Gap

inductive Piece (A : Type) where
  | live (a : A)
  | gap (word : List A)

variable {A P I : Type}

def symbol : Piece A → Option A
  | .live a => some a
  | .gap _ => none

def fixedPart : Piece A → Option (List A)
  | .live _ => none
  | .gap xs => some xs

variable (act : A → P → P → A → Prop) (pass : List A → P → P → Prop)

/-- pass uses only finite exits with no changes anywhere in the gap. -/
inductive Step : Piece A → P → P → Piece A → Prop where
  | live {a p q b} : act a p q b → Step (.live a) p q (.live b)
  | gap {xs p q} : pass xs p q → Step (.gap xs) p q (.gap xs)

inductive Same (pass : List A → P → P → Prop) : Piece A → Piece A → Prop where
  | live (a) : Same pass (.live a) (.live a)
  | gap {xs ys} (empty : xs = [] ↔ ys = [])
      (table : ∀ p q, pass xs p q ↔ pass ys p q) :
      Same pass (.gap xs) (.gap ys)

theorem step_transfer {r d t : Piece A} {p q : P}
    (m : Same pass r d) (s : Step act pass r p q t) :
    ∃ u, Step act pass d p q u ∧ Same pass t u := by
  cases s with
  | live localStep =>
    cases m
    exact ⟨_, .live localStep, .live _⟩
  | gap path =>
    cases m with
    | gap emp tbl => exact ⟨_, .gap ((tbl _ _).mp path), .gap emp tbl⟩

private theorem same_symbol {x y : Piece A} (h : Same pass x y) :
    symbol x = symbol y := by
  cases h <;> rfl

private theorem step_fixed {x y : Piece A} {p q : P} (h : Step act pass x p q y) :
    fixedPart y = fixedPart x := by
  cases h <;> rfl

variable [DecidableEq I]

def put (t : I → Piece A) (k : I) (x : Piece A) (i : I) :=
  if i = k then x else t i

inductive Run : (I → Piece A) → List (I × P × P) → (I → Piece A) → Prop where
  | done (r) : Run r [] r
  | next {r t x k p q tail} (step : Step act pass (r k) p q x)
      (more : Run (put r k x) tail t) : Run r ((k,p,q) :: tail) t

theorem replay {r t d : I → Piece A} {xs : List (I × P × P)}
    (w : Run act pass r xs t) (agree : ∀ i, Same pass (r i) (d i)) :
    ∃ u, Run act pass d xs u ∧ ∀ i, Same pass (t i) (u i) := by
  induction w generalizing d with
  | done => exact ⟨d, .done d, agree⟩
  | @next r t x k p q tail step _ ih =>
    obtain ⟨y, move, m⟩ := step_transfer act pass (agree k) step
    have nextAgree : ∀ i, Same pass (put r k x i) (put d k y i) := by
      intro i
      by_cases h : i = k
      · simpa [put, h] using m
      · simpa [put, h] using agree i
    obtain ⟨u, rest, last⟩ := ih nextAgree
    exact ⟨u, .next move rest, last⟩

theorem gaps_fixed {r t : I → Piece A} {xs : List (I × P × P)}
    (w : Run act pass r xs t) (i : I) : fixedPart (t i) = fixedPart (r i) := by
  induction w with
  | done => rfl
  | @next r t x k p q tail step _ ih =>
    rw [ih]
    by_cases h : i = k
    · subst i
      simp only [put, if_pos rfl]
      exact step_fixed act pass step
    · simp [put, h]

private theorem identify {x y : Piece A} (l : symbol x = symbol y)
    (g : fixedPart x = fixedPart y) : x = y := by
  cases x <;> cases y <;> simp_all [symbol, fixedPart]

/-- The donor history ys can have unrelated calls. After running the
    reference's xs on the donor layout, equality with the entire donor
    endpoint follows from the extra ordered final symbols. In particular
    any exact statement on donorEnd transfers in physical coordinates. -/
theorem exact_handoff {r rEnd donor donorEnd : I → Piece A}
    {xs ys : List (I × P × P)}
    (a : Run act pass r xs rEnd) (b : Run act pass donor ys donorEnd)
    (start : ∀ i, Same pass (r i) (donor i))
    (finish : ∀ i, symbol (rEnd i) = symbol (donorEnd i)) :
    Run act pass donor xs donorEnd := by
  obtain ⟨u, run, final⟩ := replay act pass a start
  have eq : u = donorEnd := by
    funext i
    apply identify
    · have h : symbol (rEnd i) = symbol (u i) := same_symbol pass (final i)
      exact h.symm.trans (finish i)
    · exact (gaps_fixed act pass run i).trans (gaps_fixed act pass b i).symm
  rw [← eq]
  exact run

#print axioms replay
#print axioms exact_handoff
end Gap
