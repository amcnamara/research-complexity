import Std

/- Twice the real cubic-root test in drop.md. A subcube is specified
by fixed bits and free positions (none). The integer offset includes
the translation by the chosen layer. -/

namespace Third

def phase (j : Int) : Int := if j % 3 = 0 then 2 else -1

theorem recur (j : Int) : phase j + phase (j+1) = - phase (j+2) := by
  simp only [phase]
  split <;> split <;> split <;> omega

abbrev Face := List (Option Bool)

def words : Face → List (List Bool)
  | [] => [[]]
  | some b :: f => (words f).map (b :: ·)
  | none :: f => (words f).map (false :: ·) ++ (words f).map (true :: ·)

def wt : List Bool → Int
  | [] => 0
  | b :: v => b.toNat + wt v

def score (f : Face) (j : Int) : Int :=
  ((words f).map (fun v => phase (j + wt v))).sum

theorem fixed (f : Face) (j : Int) (b : Bool) :
    score (some b :: f) j = score f (j+b.toNat) := by
  simp [score, words, List.map_map, Function.comp_def, wt, Int.add_assoc]

private theorem appendSum (l r : List Int) : (l ++ r).sum = l.sum + r.sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp [List.sum_cons, ih, Int.add_assoc]

theorem free (f : Face) (j : Int) :
    score (none :: f) j = score f j + score f (j+1) := by
  simp [appendSum, score, words, List.map_map, Function.comp_def, wt, Int.add_assoc]

/-- The score of the whole face is a translate of the same three
values, with a possible sign reversal. This quantifies over all faces. -/
theorem translate (f : Face) :
    ∃ a : Int, (∀ j, score f j = phase (j+a)) ∨ (∀ j, score f j = -phase (j+a)) := by
  induction f with
  | nil => exact ⟨0, .inl (by intro j; simp [score, words, wt])⟩
  | cons b f ih =>
    obtain ⟨a,h⟩ := ih
    cases b with
    | some b =>
      refine ⟨(b.toNat : Int)+a, ?_⟩
      rcases h with h | h
      · left; intro j; rw [fixed, h, Int.add_assoc]
      · right; intro j; rw [fixed, h, Int.add_assoc]
    | none =>
      refine ⟨a+2, ?_⟩
      rcases h with h | h
      · right
        intro j
        rw [free, h, h, show j+1+a = j+a+1 by omega,
          show j+(a+2) = j+a+2 by omega, recur]
      · left
        intro j
        rw [free, h, h, show j+1+a = j+a+1 by omega,
          show j+(a+2) = j+a+2 by omega]
        have := recur (j+a)
        omega

/-- For a distinguished coordinate, take the difference of the
two restrictions. Its sign comes only from the distinguished literal. -/
def sectionSum (b : Option Bool) (f : Face) (j : Int) (v : Bool) : Int :=
  if b = none ∨ b = some v then score f j else 0

theorem cost (b : Option Bool) (f : Face) (j : Int) :
    let D := sectionSum b f j true - sectionSum b f j false
    (-2 : Int) ≤ D ∧ D ≤ 2 := by
  have bound : -2 ≤ score f j ∧ score f j ≤ 2 := by
    obtain ⟨a,h⟩ := translate f
    rcases h with h | h <;> rw [h] <;> unfold phase <;> split <;> omega
  dsimp only
  cases b with
  | none => simp [sectionSum]
  | some b => cases b <;> simp [sectionSum] <;> omega

#print axioms recur
#print axioms translate
#print axioms cost
end Third
