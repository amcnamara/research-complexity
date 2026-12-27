import Std

/-!
The signed full-support term of hexagons.md. The local comparison may depend
on the root, but there is only one list of edges, one set of winners and one
table. The geometric construction discharging the premises is by hand.
-/

namespace SixMiddle

variable {Edge Point Record Model : Type}

/-- The coefficient-wise finite difference of COUNT, in edge order. -/
def difference (f : List Edge → Int) : List Edge → Int
  | [] => f []
  | e :: es => difference (fun l => f (e :: l) - f l) es

theorem top (f : List Edge → Int) (es : List Edge)
    (zero : ∀ l, l.Sublist es → l.length < es.length → f l = 0) :
    difference f es = f es := by
  induction es generalizing f with
  | nil => rfl
  | cons e es ih =>
    rw [difference, ih]
    · rw [zero es ((List.Sublist.refl es).cons e) (by simp), Int.sub_zero]
    · intro l sub lt
      rw [zero (e :: l) (sub.cons₂ e) (by simpa using lt),
          zero l (sub.cons e) (by simp only [List.length_cons]; omega), Int.sub_zero]

theorem missing {es l : List Edge} (sub : l.Sublist es) (nd : es.Nodup)
    (lt : l.length < es.length) : ∃ e, e ∈ es ∧ e ∉ l := by
  induction sub with
  | slnil => exact (Nat.lt_irrefl _ lt).elim
  | cons e h =>
    exact ⟨e, by simp, fun mem => (List.nodup_cons.mp nd).1 (h.subset mem)⟩
  | cons₂ a h ih =>
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp nd
    obtain ⟨e, mem, absent⟩ := ih rest (by simpa using lt)
    refine ⟨e, List.mem_cons_of_mem _ mem, ?_⟩
    intro bad
    rcases List.mem_cons.mp bad with same | m
    · subst e
      exact fresh mem
    · exact absent m

theorem loss {p q : Point → Bool} (le : ∀ y, p y = true → q y = true)
    (xs : List Point) {x : Point} (mem : x ∈ xs)
    (off : p x ≠ true) (on : q x = true) :
    xs.countP p < xs.countP q := by
  induction xs with
  | nil => simp at mem
  | cons a xs ih =>
    rw [List.countP_cons, List.countP_cons]
    rcases List.mem_cons.mp mem with same | m
    · subst a
      have cmp : xs.countP p ≤ xs.countP q :=
        List.countP_mono_left (fun y _ => le y)
      rw [if_neg off, if_pos on]
      omega
    · have strict := ih m
      by_cases hp : p a = true
      · rw [if_pos hp, if_pos (le a hp)]
        omega
      · rw [if_neg hp]
        omega

def middle (xs : List Point) (p : Point → Bool) : Int :=
  if 2 * xs.countP p = xs.length then 1 else 0

theorem contribution
    (es : List Edge) (xs : List Point) (winner : Point → Bool)
    (face : Point → List Edge) (nd : es.Nodup)
    (balanced : 2 * xs.countP winner = xs.length)
    (uses : ∀ x, face x ⊆ es)
    (covered : ∀ e ∈ es, ∃ x ∈ xs, winner x = true ∧ e ∈ face x)
    (complete : Model → Point → Record) (vote : Model → Point → Bool)
    (table : Record → Bool)
    (correct : ∀ g x, table (complete g x) = vote g x)
    (partialRecord : List Edge → Point → Record)
    (comparison : ∀ l, l.Sublist es → ∀ x, ∃ g,
      partialRecord l x = complete g x ∧
      (vote g x = true ↔ winner x = true ∧ face x ⊆ l)) :
    difference (fun l => middle xs (fun x => table (partialRecord l x))) es = 1 := by
  have localVote : ∀ l, l.Sublist es → ∀ x,
      table (partialRecord l x) = true ↔ winner x = true ∧ face x ⊆ l := by
    intro l sub x
    obtain ⟨g, eq, bit⟩ := comparison l sub x
    rw [eq, correct]
    exact bit
  rw [top]
  · have same : (fun x => table (partialRecord es x)) = winner := by
      funext x
      apply Bool.eq_iff_iff.mpr
      simpa only [uses x, and_true] using localVote es (.refl es) x
    rw [same, middle, if_pos balanced]
  · intro l sub lt
    obtain ⟨e, m, gone⟩ := missing sub nd lt
    obtain ⟨x, hx, win, mem⟩ := covered e m
    have less := loss (p := fun y => table (partialRecord l y)) (q := winner)
      (fun y hy => ((localVote l sub y).mp hy).1)
      xs hx (fun h => gone (((localVote l sub x).mp h).2 mem)) win
    rw [middle, if_neg (by omega)]

end SixMiddle

#print axioms SixMiddle.contribution
