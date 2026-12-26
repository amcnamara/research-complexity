import Weight

/-! Only the sum at a reporting label is supported on valid answers.
A common residual allows us to insert the answer's factor once. -/

namespace Extra
open Residual Pointers Finset
open scoped Classical
variable {t : ℕ}

def Away (A : Group t) (F : Input t → ℤ) :=
  ∀ i ∈ A, ∀ y, SingleRow i y → ∀ x, F (x+y) = F x

def Kills (h : Factor t) (U C : Finset (Tag t)) (G : List (Group t)) (g : Input t → ℤ) :=
  ∀ A ∈ G, ∀ u ∈ U, u ∉ C → ∀ F, Away A F → ∑ x, h A u x * (F x * g x) = 0

/-- Each term of the zero-parameter expansion uses distinct tags.
A group outside the eligible set must occur. -/
theorem full {h : Factor t} (locality : LocalFactor h)
    {s : ℕ} {G : List (Group t)} (split : SplitRows s G)
    {U C : Finset (Tag t)} (small : C.card < G.length)
    {g : Input t → ℤ} (kills : Kills h U C G g) :
    ∑ x, weight h G U 0 x * g x = 0 := by
  induction G generalizing U C g with
  | nil => simp at small
  | cons A G ih =>
    obtain ⟨_,disj,tail⟩ := split
    simp only [weight,zero_mul,sub_zero,sum_mul]
    rw [sum_comm]
    apply sum_eq_zero
    intro u hu
    by_cases live : u ∈ C
    · have less : (C.erase u).card < G.length := by
        have hc := card_pos.mpr (show C.Nonempty from ⟨u,live⟩)
        rw [card_erase_of_mem live]
        rw [List.length_cons] at small
        omega
      have next : Kills h (U.erase u) (C.erase u) G (fun x => h A u x * g x) := by
        intro B hb v hv hn F hF
        obtain ⟨ne,mem⟩ := mem_erase.mp hv
        have old : v ∉ C := fun h => hn (mem_erase.mpr ⟨ne,h⟩)
        have fix : Away B (fun x => F x * h A u x) := by
          intro i hi y hy x
          have ha : i ∉ A := fun ha => disjoint_left.mp (disj B hb) ha hi
          simp only [hF i hi y hy,locality A u i y hy ha]
        simpa only [mul_assoc] using kills B (List.mem_cons_of_mem _ hb) v mem old _ fix
      simp_rw [mul_comm (h A u _) (weight h G _ _ _),mul_assoc]
      exact ih tail less next
    · have fix : Away A (weight h G (U.erase u) 0) := by
        intro i hi y hy
        exact local_weight locality _ _ _ i y hy (fun B hb => disjoint_left.mp (disj B hb) hi)
      simp_rw [mul_assoc]
      exact kills A (by simp) u hu live _ fix

def boost (w d : Tag t) : Factor t :=
  fun A u x => if u = w then H A d x * H A w x else H A u x

theorem local_boost (w d : Tag t) : LocalFactor (boost w d) := by
  intro A u i y hy hi x
  simp only [boost,local_H A _ i y hy hi]

theorem boost_valid (w : Tag t) {x : Input t} {d : Tag t} (hv : Valid x d)
    (G : List (Group t)) (U : Finset (Tag t)) (k : ℤ) :
    weight (boost w d) G U k x = weight H G U k x := by
  have eq (A : Group t) (u : Tag t) : boost w d A u x = H A u x := by
    by_cases he : u = w <;> simp [boost,he,permitted hv]
  induction G generalizing U k with
  | nil => rfl
  | cons A G ih => simp only [weight,eq,ih]

/-- A translation outside a bounded set C of tags can shift the residual
at any other tag in one row, preserving the shared observation and the term. -/
def Shifts (s : ℕ) (w : Tag t) (C : Finset (Tag t)) (g : Input t → ℤ) :=
  ∀ A : Group t, s < A.card → ∀ u ∉ C, ∃ i ∈ A, ∀ b : Q,
    ∃ y, SingleRow i y ∧ readAt y u i = b ∧ readAt y w = 0 ∧ ∀ x, g (x+y) = g x

variable {s : ℕ} {w d : Tag t} {G : List (Group t)} {g : Input t → ℤ}
    {C : Finset (Tag t)}

theorem split_size (split : SplitRows s G) (A : Group t) (ha : A ∈ G) : s < A.card := by
  induction G with
  | nil => simp at ha
  | cons B G ih =>
    rcases List.mem_cons.mp ha with rfl | h
    · exact split.1
    exact ih split.2.2 h

theorem kill_piece (split : SplitRows s G) (hw : w ∈ C) (size : C.card ≤ G.length)
    (move : Shifts s w C g) (d : Tag t) :
    ∑ x, weight (boost w d) G (univ.erase d) 0 x * g x = 0 := by
  let a := if d ∈ C then d else w
  have ha : a ∈ C := by unfold a; split <;> assumption
  have small : (C.erase a).card < G.length := by
    have hc := card_pos.mpr (show C.Nonempty from ⟨a,ha⟩)
    rw [card_erase_of_mem ha]; omega
  apply full (local_boost w d) split small
  intro A hA u hu hn F hF
  have big := split_size split A hA
  have ud := (mem_erase.mp hu).1
  by_cases e : u = w
  · subst u
    have out : d ∉ C := by
      intro hd
      exact hn (mem_erase.mpr ⟨by simpa only [a,if_pos hd] using ud,hw⟩)
    obtain ⟨i,hi,h⟩ := move A big d out
    simp only [boost,if_true,mul_assoc]
    apply cancel A i hi d
    intro b
    obtain ⟨y,hy,hd,hw',hg⟩ := h b
    refine ⟨y,hy,hd,?_⟩
    intro x
    have same : readAt (x+y) w = readAt x w := by funext j; simp [read_add,hw']
    simp only [H,same,hg,hF i hi y hy]
  · have out : u ∉ C := by
      intro h
      exact hn (mem_erase.mpr ⟨by unfold a; split <;> assumption,h⟩)
    obtain ⟨i,hi,h⟩ := move A big u out
    simp only [boost,if_neg e]
    apply cancel A i hi u
    intro b
    obtain ⟨y,hy,hd,_,hg⟩ := h b
    exact ⟨y,hy,hd,fun x => congrArg₂ (· * ·) (hF i hi y hy x) (hg x)⟩

/-- The shared tag w need not equal the reported tag d. No support
condition is imposed on individual terms, only on their signed sum. -/
theorem transfer {I : Type} [Fintype I] (split : SplitRows s G)
    (parts : I → Input t → ℤ) (f : Input t → ℤ)
    (stable : ∀ i, ∃ C, w ∈ C ∧ C.card ≤ G.length ∧ Shifts s w C (parts i))
    (expand : ∀ x, f x = ∑ i, parts i x)
    (correct : ∀ x, f x ≠ 0 → Valid x d) :
    ∑ x, weight H G univ 1 x * f x = 0 := by
  have replace (x : Input t) : weight H G univ 1 x * f x =
      weight (boost w d) G (univ.erase d) 0 x * f x := by
    by_cases e : f x = 0
    · simp [e]
    have hv := correct x e
    rw [boost_valid w hv]
    have step := remove_valid hv G (univ.erase d) (by simp) 0
    rw [insert_erase (mem_univ d),zero_add] at step
    rw [step]
  simp_rw [replace,expand,mul_sum]
  rw [sum_comm]
  apply sum_eq_zero
  intro i _
  obtain ⟨C,hw,sz,h⟩ := stable i
  exact kill_piece split hw sz h d

#print axioms Extra.transfer
end Extra
