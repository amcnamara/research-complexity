import Std

/- Local suffix semantics for the proof in prefix.md.
   Put the head at relative coordinate zero at the cut. A transition sees
   exactly the control, the current input (none at end), and the work symbol.
   Neither absolute time nor absolute head position is an argument. -/
namespace SuffixRead

variable {Q Γ A : Type}

structure Machine (Q Γ : Type) where
  final : Q → Prop
  step : Q → Option Bool → Γ → Q → Γ → Bool → Int → Prop

def writeAt (tape : Int → Γ) (h : Int) (w : Γ) : Int → Γ :=
  fun j => if j = h then w else tape j

/-- An accepting suffix path, indexed by the actual ordered list of reads.
    The work move and the optional input advance happen after the read. -/
inductive Path (M : Machine Q Γ) :
    Q → List Bool → Int → (Int → Γ) → List Int → Prop where
  | stop {q s h t} (ok : M.final q) : Path M q s h t []
  | tick {q s h t next w advance δ rest}
      (localStep : M.step q s.head? (t h) next w advance δ)
      (unit : -1 ≤ δ ∧ δ ≤ 1)
      (later : Path M next (if advance then s.tail else s)
        (h + δ) (writeAt t h w) rest) :
      Path M q s h t (h :: rest)

/-- The second tape need not have been going to scan the same interval. -/
theorem replay {M : Machine Q Γ} {q s h t reads}
    (path : Path M q s h t reads) (other : Int → Γ)
    (same : ∀ j ∈ reads, t j = other j) : Path M q s h other reads := by
  induction path generalizing other with
  | stop ok => exact .stop ok
  | @tick q s h t next w advance δ rest localStep unit later ih =>
      apply Path.tick (next := next) (w := w) (advance := advance) (δ := δ)
      · rw [← same h (by simp)]
        exact localStep
      · exact unit
      · apply ih
        intro j hj
        by_cases e : j = h
        · simp [writeAt, e]
        · simp [writeAt, e, same j (List.mem_cons_of_mem h hj)]

/-- Reachable is before the first read of the rest of the input. It can
    depend on the whole prefix, including nondeterministic choices.
    Soundness applies to all continuations of each such configuration. -/
theorem forcedByReads {M : Machine Q Γ}
    (reachable : A → Q → (Int → Γ) → Prop)
    (yes : A → List Bool → Prop)
    (sound : ∀ a q t s reads, reachable a q t → Path M q s 0 t reads → yes a s)
    {a b : A} {q : Q} {s : List Bool} {t other : Int → Γ} {reads : List Int}
    (forces : ∀ x, yes x s → x = a)
    (run : Path M q s 0 t reads)
    (cameFrom : reachable b q other)
    (same : ∀ j ∈ reads, t j = other j) : b = a := by
  exact forces b (sound b q other s reads cameFrom (replay run other same))

/-- If changing the first half while fixing a saturated second half would
    strictly increase cost, the outside forces the chosen block pattern.
    No representation of circuits or gate restrictions is assumed here. -/
theorem fixedHalf {F : Type} (cost : F → Nat) (joint : F → F → Nat)
    (block : F → A) (s : Nat) (a : A)
    (saturated : ∃ g, cost g = s ∧ block g = a)
    (repeatCost : ∀ g, joint g g ≤ cost g)
    (loss : ∀ f g, cost g = s → f ≠ g → cost g < joint f g) :
    ∃ g, joint g g ≤ s ∧ ∀ f, joint f g ≤ s → block f = a := by
  obtain ⟨g, hg, ha⟩ := saturated
  refine ⟨g, hg ▸ repeatCost g, ?_⟩
  intro f hf
  by_cases eq : f = g
  · exact eq.symm ▸ ha
  · exact False.elim ((Nat.not_lt_of_ge (by rw [hg]; exact hf)) (loss f g hg eq))

#print axioms replay
#print axioms forcedByReads
#print axioms fixedHalf
end SuffixRead
