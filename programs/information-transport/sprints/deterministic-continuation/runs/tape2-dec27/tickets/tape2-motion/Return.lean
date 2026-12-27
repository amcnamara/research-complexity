import Std

/- For one fixed ending a port includes the cursor, the finite control and
   the landing side. The current zone may be a single block, an interval
   of whole cells, or a component of the unchanged exterior. A local step
   here is a whole visit and has no fixed duration. -/
namespace LocalReturn

section Visits
variable {B Q S : Type} [DecidableEq B]
variable (zone : Q → B) (visit : Q → S → Q → S → Prop)

def put (store : B → S) (b : B) (s : S) (i : B) := if i = b then s else store i

/-- A common series of ports on the entire tape. The last port can carry
    a terminal verdict. Each visit changes only its departing zone. -/
inductive Run : (B → S) → Q → List Q → Prop where
  | done (w q) : Run w q []
  | step {w q r s tail} (localStep : visit q (w (zone q)) r s)
      (later : Run (put w (zone q) s) r tail) : Run w q (r :: tail)

/-- A separate witness for one zone, with memory between its visits. -/
def Supports (b : B) (s : S) (q : Q) : List Q → Prop
  | [] => True
  | r :: tail =>
    if zone q = b then ∃ u, visit q s r u ∧ Supports b u r tail
    else Supports b s r tail

theorem project {w q qs} (run : Run zone visit w q qs) (b : B) :
    Supports zone visit b (w b) q qs := by
  induction run with
  | done => trivial
  | @step w q r s tail current _ ih =>
    rw [Supports]
    by_cases eq : zone q = b
    · subst b
      rw [if_pos rfl]
      exact ⟨s, current, by simpa [put] using ih⟩
    · rw [if_neg eq]
      simpa [put, Ne.symm eq] using ih

theorem assemble {w : B → S} {q qs}
    (localOK : ∀ b, Supports zone visit b (w b) q qs) :
    Run zone visit w q qs := by
  induction qs generalizing w q with
  | nil => exact .done w q
  | cons r tail ih =>
    have h := localOK (zone q)
    rw [Supports, if_pos rfl] at h
    obtain ⟨s, current, next⟩ := h
    apply Run.step current
    apply ih
    intro b
    by_cases eq : zone q = b
    · subst b
      simpa [put] using next
    · have h' := localOK b
      rw [Supports, if_neg eq] at h'
      simpa [put, Ne.symm eq] using h'

/-- A table sufficient for every unedited visit records only ports.
    Matching the exit is enough even if a substitution takes longer. -/
def Quiet (b : B) (s : S) (q : Q) : List Q → Prop
  | [] => True
  | r :: tail => (zone q = b → visit q s r s) ∧ Quiet b s r tail

theorem replaceQuiet {b : B} {s s' : S} {q qs}
    (quiet : Quiet zone visit b s q qs)
    (matchTable : ∀ a r, zone a = b → visit a s r s → visit a s' r s') :
    Supports zone visit b s' q qs := by
  induction qs generalizing q with
  | nil => trivial
  | cons r tail ih =>
    rw [Quiet] at quiet
    rw [Supports]
    by_cases eq : zone q = b
    · rw [if_pos eq]
      exact ⟨s', matchTable q r eq (quiet.1 eq), ih quiet.2⟩
    · rw [if_neg eq]
      exact ih quiet.2

/-- Simultaneous replacement, including adjacent replaced regions, on
    the same ending. The last alternative supplies ordered donor visits
    with matching ports, without matching the original initial symbols. -/
theorem exchange {w w' : B → S} {q qs}
    (run : Run zone visit w q qs)
    (rule : ∀ b, w' b = w b ∨
        (Quiet zone visit b (w b) q qs ∧
         ∀ a r, zone a = b → visit a (w b) r (w b) → visit a (w' b) r (w' b)) ∨
        Supports zone visit b (w' b) q qs) :
    Run zone visit w' q qs := by
  apply assemble
  intro b
  rcases rule b with e | ⟨silent, tbl⟩ | order
  · rw [e]
    exact project zone visit run b
  · exact replaceQuiet zone visit silent tbl
  · exact order
end Visits

section Charge
variable {I B T : Type}

/-- Number the qualifying advances within each block. Number the
    crossings of each internal edge in chronological order. -/
private theorem capacity {r c h q : Nat} (wide : 2 ≤ r) (rate : 2*c*q ≤ h) :
    c*r*q ≤ (r-1)*h := by
  calc
    c*r*q = r*(c*q) := by ac_rfl
    _ ≤ ((r-1)*2)*(c*q) := Nat.mul_le_mul_right _ (by omega)
    _ = (r-1)*(2*c*q) := by ac_rfl
    _ ≤ (r-1)*h := Nat.mul_le_mul_left _ rate

/-- Each qualifying advance gets q different physical moves within its
    block on a single path. No injectivity between different paths is
    required. valid and unique concern crossings, not advances. -/
theorem allocate (block : I → B) (rank : I → Nat)
    (cross : B → Nat → Nat → T) (nearby : B → T → Prop)
    (r c h q : Nat) (wide : 2 ≤ r) (many : 0 < h) (rate : 2*c*q ≤ h)
    (bound : ∀ i, rank i < c*r)
    (numbered : ∀ i j, block i = block j → rank i = rank j → i = j)
    (valid : ∀ b e l, e < r-1 → l < h → nearby b (cross b e l))
    (unique : ∀ a b e f l m, e < r-1 → f < r-1 → l < h → m < h →
        cross a e l = cross b f m → a = b ∧ e = f ∧ l = m) :
    ∃ pay : I → Fin q → T,
      (∀ i u, nearby (block i) (pay i u)) ∧
      ∀ i j u v, pay i u = pay j v → i = j ∧ u = v := by
  let slot (i : I) (u : Fin q) := rank i * q + u.val
  have range (i : I) (u : Fin q) : slot i u / h < r-1 := by
    apply (Nat.div_lt_iff_lt_mul many).2
    apply Nat.lt_of_lt_of_le _ (capacity wide rate)
    have up := Nat.mul_le_mul_right q (Nat.succ_le_of_lt (bound i))
    rw [Nat.succ_mul] at up
    exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left u.isLt _) up
  refine ⟨fun i u => cross (block i) (slot i u / h) (slot i u % h), ?_, ?_⟩
  · exact fun i u => valid _ _ _ (range i u) (Nat.mod_lt _ many)
  · intro i j u v eq
    obtain ⟨same, quot, rem⟩ := unique _ _ _ _ _ _ (range i u) (range j v)
      (Nat.mod_lt _ many) (Nat.mod_lt _ many) eq
    have slots : slot i u = slot j v := by
      have a := Nat.mod_add_div (slot i u) h
      rw [quot, rem, Nat.mod_add_div] at a
      exact a.symm
    have mono (x y : I) (p t : Fin q) (lt : rank x < rank y) : slot x p < slot y t := by
      have a := Nat.mul_le_mul_right q (Nat.succ_le_of_lt lt)
      rw [Nat.succ_mul] at a
      exact Nat.lt_of_lt_of_le (Nat.add_lt_add_left p.isLt _)
        (Nat.le_trans a (Nat.le_add_right _ t.val))
    have eqrank : rank i = rank j := by
      rcases Nat.lt_trichotomy (rank i) (rank j) with lt | sameRank | gt
      · exact False.elim ((Nat.ne_of_lt (mono i j u v lt)) slots)
      · exact sameRank
      · exact False.elim ((Nat.ne_of_lt (mono j i v u gt)) slots.symm)
    refine ⟨numbered i j same eqrank, Fin.ext ?_⟩
    unfold slot at slots
    rw [eqrank] at slots
    exact Nat.add_left_cancel slots
end Charge

#print axioms project
#print axioms assemble
#print axioms replaceQuiet
#print axioms exchange
#print axioms allocate
end LocalReturn
