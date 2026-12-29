import Std

/-! The two-read obstruction on labelled coordinates. The final theorem uses
    only explicit row supports, a finite list of all coordinates, and the
    equations of a simple mutual path ending in a sink. -/
namespace TwoReads

variable {ι : Type}
abbrev Word (ι : Type) := ι → Bool
abbrev Rows (ι : Type) := ι → ι → Bool

def total (l : List ι) (f : ι → Nat) := (l.map f).sum

@[simp] theorem sum_empty (l : List ι) :
    (l.map (fun _ => (0 : Nat))).sum = 0 := by
  induction l <;> simp_all

theorem add (l : List ι) (f g : ι → Nat) :
    total l (fun i => f i + g i) = total l f + total l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
      simp [total] at *
      omega

theorem swap (l k : List ι) (f : ι → ι → Nat) :
    total l (fun i => total k (f i)) =
    total k (fun j => total l (fun i => f i j)) := by
  induction l with
  | nil =>
      simp [total]
  | cons a l ih =>
      change total k (f a) + total l (fun i => total k (f i)) =
        total k (fun j => f a j + total l (fun i => f i j))
      rw [add, ih]

theorem mono (l : List ι) {f g : ι → Nat} (h : ∀ i, f i ≤ g i) :
    total l f ≤ total l g := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons a l ih => exact Nat.add_le_add (h a) ih

theorem atMost (l : List ι) (f : ι → Nat) (h : ∀ i, f i ≤ 1) :
    total l f ≤ l.length := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons a l ih =>
      change f a + total l f ≤ l.length + 1
      have := h a
      omega

theorem strict (l : List ι) {f g : ι → Nat} (h : ∀ i, f i ≤ g i)
    (i : ι) (hi : i ∈ l) (hlt : f i < g i) : total l f < total l g := by
  induction l with
  | nil => contradiction
  | cons a l ih =>
      change f a + total l f < g a + total l g
      rcases List.mem_cons.mp hi with rfl | hin
      · have := mono l h
        omega
      · have := ih hin
        have := h a
        omega

def diff (x y : Word ι) (i : ι) := (x i ^^ y i).toNat
def dist (l : List ι) (x y : Word ι) := total l (diff x y)
def reads (A : Rows ι) (x y : Word ι) (r j : ι) :=
  if A r j then diff x y j else 0

def Supported (F : Word ι → Word ι) (A : Rows ι) :=
  ∀ x y r, (∀ i, A r i = true → x i = y i) → F x r = F y r

def Budget (l : List ι) (A B : Rows ι) :=
  ∀ j, total l (fun r => (A r j).toNat + (B r j).toNat) ≤ 2

theorem diff_one {x y : Word ι} {i : ι} (h : x i ≠ y i) :
    diff x y i = 1 := by
  unfold diff
  cases ha : x i <;> cases hb : y i <;> simp_all

theorem diff_small (x y : Word ι) (i : ι) : diff x y i ≤ 1 := by
  unfold diff
  cases x i ^^ y i <;> decide

variable {l : List ι} {F G : Word ι → Word ι} {A B : Rows ι}

theorem dist_pos (all : ∀ i, i ∈ l) {x y : Word ι} (ne : x ≠ y) :
    0 < dist l x y := by
  have h : ¬∀ i, x i = y i := fun e => ne (funext e)
  obtain ⟨i, hi⟩ := Classical.not_forall.mp h
  have := strict l (f := fun _ => 0) (g := diff x y)
    (fun _ => Nat.zero_le _) i (all i) (by simp [diff_one hi])
  simpa [dist, total] using this

theorem row_le (all : ∀ i, i ∈ l) (h : Supported F A) (x y : Word ι) (r : ι) :
    diff (F x) (F y) r ≤ total l (reads A x y r) := by
  by_cases he : F x r = F y r
  · simp [diff, he]
  have hne : ¬∀ i, A r i = true → x i = y i := fun e => he (h x y r e)
  obtain ⟨i, hi⟩ := Classical.not_forall.mp hne
  have hai : A r i = true := by
    apply Classical.byContradiction
    intro ha
    exact hi (fun t => False.elim (ha t))
  have hd : x i ≠ y i := fun t => hi (fun _ => t)
  have ht := strict l (f := fun _ => 0) (g := reads A x y r)
    (fun _ => Nat.zero_le _) i (all i) (by simp [reads, hai, diff_one hd])
  rw [diff_one he]
  simpa [total] using ht

theorem joint (all : ∀ i, i ∈ l) (hf : Supported F A) (hg : Supported G B)
    (budget : Budget l A B) (x y : Word ι) :
    dist l (F x) (F y) + dist l (G x) (G y) ≤ dist l x y + dist l x y ∧
    (dist l (F x) (F y) + dist l (G x) (G y) = dist l x y + dist l x y →
      ∀ r, total l (reads A x y r) ≤ 1 ∧ total l (reads B x y r) ≤ 1) := by
  let cost := fun r => total l (reads A x y r) + total l (reads B x y r)
  let delta := fun r => diff (F x) (F y) r + diff (G x) (G y) r
  have lo : ∀ r, delta r ≤ cost r :=
    fun r => Nat.add_le_add (row_le all hf x y r) (row_le all hg x y r)
  have hi : total l cost ≤ dist l x y + dist l x y := by
    unfold cost dist
    rw [add, swap l l (reads A x y), swap l l (reads B x y), ← add, ← add]
    apply mono
    intro j
    rw [← add]
    unfold reads diff
    cases x j ^^ y j with
    | false => simp [total]
    | true =>
        have h : ∀ a b : Bool,
            (if a then 1 else 0) + (if b then 1 else 0) = a.toNat + b.toNat := by decide
        simp only [Bool.toNat_true, h]
        exact budget j
  have de : total l delta = dist l (F x) (F y) + dist l (G x) (G y) := add _ _ _
  refine ⟨de ▸ (Nat.le_trans (mono l lo) hi), ?_⟩
  intro eq r
  have he : cost r ≤ delta r := by
    apply Nat.le_of_not_gt
    intro lt
    have := strict l lo r (all r) lt
    omega
  have a := row_le all hf x y r
  have b := row_le all hg x y r
  have := diff_small (F x) (F y) r
  have := diff_small (G x) (G y) r
  unfold delta cost at he
  omega

/-- A drop would persist through all t remaining steps. -/
theorem no_drop (d : Nat → Nat) (t : Nat)
    (pos : 0 < d t) (cap : d 0 ≤ t)
    (curve : ∀ k, k + 2 ≤ t → d k + d (k+2) ≤ d (k+1) + d (k+1)) :
    d 0 ≤ d 1 := by
  apply Nat.le_of_not_gt
  intro drop
  have desc : ∀ k, k ≤ t → d k + k ≤ d 0 ∧ (k < t → d (k+1) < d k) := by
    intro k
    induction k with
    | zero => exact fun _ => ⟨Nat.le_refl _, fun _ => drop⟩
    | succ k ih =>
        intro hk
        obtain ⟨bound, step⟩ := ih (by omega)
        have := step hk
        refine ⟨by omega, ?_⟩
        intro h
        have := curve k h
        change d (k+2) < d (k+1)
        omega
  have := (desc t (Nat.le_refl _)).1
  omega

def Thin (l : List ι) (A : Rows ι) (u : Nat → Word ι) :=
  ∀ p q, p ≤ l.length + 1 → q ≤ l.length + 1 → ∀ r,
    total l (reads A (u p) (u q) r) ≤ 1

theorem interior (all : ∀ i, i ∈ l) (hf : Supported F A) (hg : Supported G B)
    (budget : Budget l A B) (v : Nat → Word ι) (L : Nat)
    (len : 3*l.length + 1 ≤ L)
    (simple : ∀ i j, i ≤ L → j ≤ L → i ≠ j → v i ≠ v j)
    (path : ∀ i, i < L → F (v i) = v (i+1) ∧ G (v (i+1)) = v i) :
    Thin l A (fun k => v (l.length+k)) ∧ Thin l B (fun k => v (l.length+k)) := by
  let m := l.length
  change 3*m + 1 ≤ L at len
  have enough : ∀ p q, p ≤ m + 1 → q ≤ m + 1 → ∀ r,
      total l (reads A (v (m+p)) (v (m+q)) r) ≤ 1 ∧
      total l (reads B (v (m+p)) (v (m+q)) r) ≤ 1 := by
    intro p q hp hq
    by_cases eq : p = q
    · subst q
      simp [total, show ∀ (H : Rows ι) x r, reads H x x r = fun _ => 0 by
        intro H x r; funext j; simp [reads, diff]]
    let d := fun t => dist l (v (p+t)) (v (q+t))
    have pos : ∀ t, t ≤ 2*m → 0 < d t := by
      intro t ht
      exact dist_pos all (simple _ _ (by omega) (by omega) (by omega))
    have cap : d m ≤ m := atMost _ _ (diff_small _ _)
    have hm : 0 < m := Nat.lt_of_lt_of_le (pos m (by omega)) cap
    have step : ∀ t, 0 < t → t < 2*m →
        dist l (F (v (p+t))) (F (v (q+t))) +
        dist l (G (v (p+t))) (G (v (q+t))) = d (t+1) + d (t-1) := by
      intro t ht bound
      have back : ∀ a, a ≤ m+1 → G (v (a+t)) = v (a+(t-1)) := by
        intro a ha
        have h := (path (a+(t-1)) (by omega)).2
        rw [show a+(t-1)+1 = a+t by omega] at h
        exact h
      rw [(path (p+t) (by omega)).1, (path (q+t) (by omega)).1, back p hp, back q hq]
      simp [d, Nat.add_assoc]
    have curve : ∀ t, 0 < t → t < 2*m → d (t+1) + d (t-1) ≤ d t + d t := by
      intro t ht ht'
      rw [← step t ht ht']
      exact (joint all hf hg budget _ _).1
    have left : d m ≤ d (m-1) := by
      apply no_drop (fun k => d (m-k)) m (by simpa using pos 0 (by omega)) cap
      intro k hk
      have h := curve (m-(k+1)) (by omega) (by omega)
      rw [show m-(k+1)+1=m-k by omega, show m-(k+1)-1=m-(k+2) by omega] at h
      exact h
    have right : d m ≤ d (m+1) := by
      apply no_drop (fun k => d (m+k)) m (pos (m+m) (by omega)) cap
      intro k hk
      have h := curve (m+k+1) (by omega) (by omega)
      rw [show m+k+1-1=m+k by omega, Nat.add_comm (d (m+k+1+1))] at h
      exact h
    rw [Nat.add_comm m p, Nat.add_comm m q]
    apply (joint all hf hg budget _ _).2
    rw [step m hm (by omega)]
    have := curve m hm (by omega)
    change d (m+1) + d (m-1) = d m + d m
    omega
  exact ⟨fun p q a b r => (enough p q a b r).1, fun p q a b r => (enough p q a b r).2⟩


/- A finite signed-coordinate hull replaces affine dimension. Include a
   dummy coordinate for constant functions. -/
def obs (x : Word ι) : Option ι → Bool
  | none => false
  | some i => x i

def Same (u : Nat → Word ι) (k : Nat) (i j : Option ι) :=
  ∃ b, ∀ t, t ≤ k → obs (u t) i = (obs (u t) j ^^ b)

def Hull (u : Nat → Word ι) (k : Nat) (x : Word ι) :=
  ∀ i j b, (∀ t, t ≤ k → obs (u t) i = (obs (u t) j ^^ b)) →
    obs x i = (obs x j ^^ b)

variable {u : Nat → Word ι} {k : Nat} {i j : Option ι}

theorem Same.refl (u : Nat → Word ι) (k : Nat) (i : Option ι) : Same u k i i :=
  ⟨false, fun _ _ => by simp⟩

theorem Same.sym (h : Same u k i j) : Same u k j i := by
  obtain ⟨b, h⟩ := h
  exact ⟨b, fun t ht => by rw [h t ht]; simp [Bool.xor_assoc]⟩

theorem Same.trans {a : Option ι} (h : Same u k i j) (g : Same u k j a) :
    Same u k i a := by
  obtain ⟨b, h⟩ := h
  obtain ⟨c, g⟩ := g
  exact ⟨c ^^ b, fun t ht => by rw [h t ht, g t ht, Bool.xor_assoc]⟩

theorem Same.prev (h : Same u (k+1) i j) : Same u k i j := by
  obtain ⟨b, h⟩ := h
  exact ⟨b, fun t ht => h t (by omega)⟩

theorem nodup_le {α : Type} (xs ys : List α) (n : xs.Nodup)
    (incl : ∀ x, x ∈ xs → x ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
      obtain ⟨fresh, ok⟩ := List.nodup_cons.mp n
      have ha := incl a (by simp)
      have sub : ∀ x, x ∈ xs → x ∈ ys.erase a := by
        intro x hx
        have ne : x ≠ a := fun eq => fresh (eq ▸ hx)
        exact (List.mem_erase_of_ne ne).mpr (incl x (by simp [hx]))
      have bound := ih _ ok sub
      have pos := List.length_pos_of_mem ha
      rw [List.length_erase_of_mem ha] at bound
      simp only [List.length_cons]
      omega

theorem plateau (all : ∀ i, i ∈ l) (u : Nat → Word ι) :
    ∃ k ≤ l.length, Hull u k (u (k+1)) := by
  classical
  apply Classical.byContradiction
  intro fail
  have split : ∀ k, k ≤ l.length →
      ∃ i j, Same u k i j ∧ ¬Same u (k+1) i j := by
    intro k hk
    apply Classical.byContradiction
    intro bad
    apply fail
    refine ⟨k, hk, ?_⟩
    intro i j b agree
    have next : Same u (k+1) i j := by
      apply Classical.byContradiction
      exact fun no => bad ⟨i, j, ⟨b, agree⟩, no⟩
    obtain ⟨c, next⟩ := next
    have eq : c = b :=
      Bool.xor_right_inj.mp ((next 0 (Nat.zero_le _)).symm.trans (agree 0 (Nat.zero_le _)))
    rw [← eq]
    exact next (k+1) (Nat.le_refl _)
  have reps : ∀ k, k ≤ l.length+1 → ∃ xs : List (Option ι), xs.length = k+1 ∧
      xs.Nodup ∧ (∀ a, a ∈ xs → ∀ b, b ∈ xs → Same u k a b → a = b) := by
    intro k
    induction k with
    | zero => exact fun _ => ⟨[none], rfl, by simp, by simp⟩
    | succ k ih =>
        intro hk
        obtain ⟨xs, len, nd, sep⟩ := ih (by omega)
        obtain ⟨i, j, was, now⟩ := split k (by omega)
        have fresh : ∃ v, ∀ b, b ∈ xs → ¬Same u (k+1) v b := by
          by_cases repI : ∃ a, a ∈ xs ∧ Same u (k+1) i a
          · obtain ⟨a, ha, ia⟩ := repI
            refine ⟨j, ?_⟩
            intro b hb jb
            have eq := sep a ha b hb ((ia.prev.sym.trans was).trans jb.prev)
            subst b
            exact now (ia.trans jb.sym)
          · exact ⟨i, fun b hb ib => repI ⟨b, hb, ib⟩⟩
        obtain ⟨v, fresh⟩ := fresh
        have absent : v ∉ xs := fun hv => fresh v hv (Same.refl _ _ _)
        refine ⟨v :: xs, by simp [len], List.nodup_cons.mpr ⟨absent, nd⟩, ?_⟩
        intro a ha b hb ab
        rcases List.mem_cons.mp ha with rfl | hin <;>
          rcases List.mem_cons.mp hb with rfl | hb
        · rfl
        · exact False.elim (fresh _ hb ab)
        · exact False.elim (fresh _ hin ab.sym)
        · exact sep _ hin _ hb ab.prev
  obtain ⟨xs, len, nd, _⟩ := reps (l.length+1) (Nat.le_refl _)
  have h := nodup_le xs (none :: l.map some) nd (by
    intro x _
    cases x with
    | none => simp
    | some i => simp [all i])
  simp at h
  omega


def Literal (F : Word ι → Word ι) (u : Nat → Word ι) (k : Nat) :=
  ∀ r, ∃ i b, ∀ x, Hull u k x → obs (F x) r = (obs x i ^^ b)

theorem unique_read (all : ∀ i, i ∈ l) {cost : ι → Nat} (cap : total l cost ≤ 1)
    {a b : ι} (ha : cost a = 1) (hb : cost b = 1) : a = b := by
  classical
  apply Classical.byContradiction
  intro ne
  let f := fun i => if i = a then cost i else 0
  have hf : ∀ i, f i ≤ cost i := by intro i; simp [f]; split <;> simp
  have pos := strict l (f := fun _ => 0) (g := f)
    (fun _ => Nat.zero_le _) a (all a) (by simp [f, ha])
  simp only [total, sum_empty] at pos
  change 0 < total l f at pos
  have lt := strict l hf b (all b) (by simp [f, Ne.symm ne, hb])
  omega

theorem fixed {x : Word ι} {a : ι} (hx : Hull u k x)
    (h : ∀ t, t ≤ k → u t a = u 0 a) : x a = u 0 a := by
  simpa [obs] using hx (some a) none (u 0 a) (by simpa [obs] using h)

theorem literal (all : ∀ i, i ∈ l) (hf : Supported F A) (thin : Thin l A u)
    (hk : k ≤ l.length) : Literal F u k := by
  classical
  intro r
  cases r with
  | none => exact ⟨none, false, fun _ _ => rfl⟩
  | some r =>
    by_cases vary : ∃ a t, A r a = true ∧ t ≤ k ∧ u t a ≠ u 0 a
    · obtain ⟨a, t, ha, ht, ne⟩ := vary
      have others : ∀ b, A r b = true → b ≠ a → ∀ j, j ≤ k → u j b = u 0 b := by
        intro b hb hba j hj
        have eq : ∀ p q, p ≤ k → q ≤ k → u p a ≠ u q a → u p b = u q b := by
          intro p q hp hq da
          apply Classical.byContradiction
          intro db
          exact hba (unique_read all (thin p q (by omega) (by omega) r)
            (by simp [reads, hb, diff_one db]) (by simp [reads, ha, diff_one da]))
        by_cases j0 : u j a = u 0 a
        · have tj : u t a ≠ u j a := fun e => ne (e.trans j0)
          exact (eq t j ht hj tj).symm.trans (eq t 0 ht (by omega) ne)
        · exact eq j 0 hj (by omega) j0
      have fromSample : ∀ x, Hull u k x → ∀ j, j ≤ k → x a = u j a →
          F x r = F (u j) r := by
        intro x hx j hj h
        apply hf
        intro b hb
        by_cases hba : b = a
        · exact hba.symm ▸ h
        · exact (fixed hx (others b hb hba)).trans (others b hb hba j hj).symm
      by_cases same : F (u t) r = F (u 0) r
      · refine ⟨none, F (u 0) r, ?_⟩
        intro x hx
        simp only [obs, Bool.false_xor]
        by_cases h : x a = u 0 a
        · exact fromSample x hx 0 (by omega) h
        · have ht' : x a = u t a := by
            exact (show ∀ p q z : Bool, p ≠ q → z ≠ q → z = p by decide) _ _ _ ne h
          exact (fromSample x hx t ht ht').trans same
      · refine ⟨some a, u 0 a ^^ F (u 0) r, ?_⟩
        intro x hx
        simp only [obs]
        by_cases h : x a = u 0 a
        · rw [fromSample x hx 0 (by omega) h, h]
          simp [← Bool.xor_assoc]
        · have flip : ∀ p q z d e : Bool, p ≠ q → z ≠ q → d ≠ e →
              z = p ∧ d = (z ^^ (q ^^ e)) := by decide
          obtain ⟨ht', he⟩ := flip _ _ _ _ _ ne h same
          exact (fromSample x hx t ht ht').trans he
    · refine ⟨none, F (u 0) r, ?_⟩
      intro x hx
      simp only [obs, Bool.false_xor]
      apply hf
      intro b hb
      apply fixed hx
      intro t ht
      exact Classical.byContradiction (fun ne => vary ⟨b, t, hb, ht, ne⟩)


theorem member (j : Nat) (hj : j ≤ k) : Hull u k (u j) :=
  fun _ _ _ h => h j hj

theorem invariant (hf : Literal F u k) (hg : Literal G u k)
    (stop : Hull u k (u (k+1)))
    (edges : ∀ j, j ≤ k → F (u j) = u (j+1) ∧ G (u (j+1)) = u j)
    (x : Word ι) (hx : Hull u k x) : Hull u k (F x) ∧ G (F x) = x := by
  have sample : ∀ j, j ≤ k → Hull u k (F (u j)) := by
    intro j hj
    rw [(edges j hj).1]
    by_cases eq : j = k
    · exact eq.symm ▸ stop
    · exact member _ (by omega)
  have closed : Hull u k (F x) := by
    intro i j b agree
    obtain ⟨a, c, ha⟩ := hf i
    obtain ⟨d, e, hd⟩ := hf j
    rw [ha x hx, hd x hx]
    have transfer : ∀ p q r : Bool, ((p ^^ q) = r) ↔ p = (r ^^ q) := by decide
    rw [transfer]
    simp only [Bool.xor_assoc]
    apply hx
    intro t ht
    have rel := sample t ht i j b agree
    rw [ha _ (member t ht), hd _ (member t ht), transfer] at rel
    simpa only [Bool.xor_assoc] using rel
  refine ⟨closed, ?_⟩
  funext r
  obtain ⟨i, b, hi⟩ := hg (some r)
  obtain ⟨a, c, ha⟩ := hf i
  change obs (G (F x)) (some r) = obs x (some r)
  rw [hi _ closed, ha _ hx, Bool.xor_assoc]
  symm
  apply hx
  intro t ht
  rw [← Bool.xor_assoc, ← ha _ (member t ht), ← hi _ (sample t ht)]
  rw [(edges t ht).1, (edges t ht).2]

/-- For any complete list of input coordinates (one copy each suffices),
    at most two row occurrences jointly imply the simple path bound.
    The last vertex has no outgoing mutual edge. -/
theorem short_path (all : ∀ i, i ∈ l) (hf : Supported F A) (hg : Supported G B)
    (budget : Budget l A B) (v : Nat → Word ι) (L : Nat)
    (simple : ∀ i j, i ≤ L → j ≤ L → i ≠ j → v i ≠ v j)
    (path : ∀ i, i < L → F (v i) = v (i+1) ∧ G (v (i+1)) = v i)
    (sink : G (F (v L)) ≠ v L) : L ≤ 3*l.length := by
  apply Nat.le_of_not_gt
  intro long
  let u := fun k => v (l.length + k)
  obtain ⟨thinF, thinG⟩ := interior all hf hg budget v L long simple path
  obtain ⟨k, hk, stop⟩ := plateau all u
  have edges : ∀ j, j ≤ k → F (u j) = u (j+1) ∧ G (u (j+1)) = u j := by
    intro j hj
    exact path (l.length+j) (by omega)
  have stay := invariant (literal all hf thinF hk) (literal all hg thinG hk) stop edges
  have follow : ∀ j, l.length ≤ j → j ≤ L → Hull u k (v j) := by
    intro j low
    induction low with
    | refl => exact fun _ => member 0 (Nat.zero_le k)
    | @step j _ ih =>
        intro h
        rw [← (path j h).1]
        exact (stay _ (ih (by omega))).1
  exact sink (stay _ (follow L (by omega) (Nat.le_refl _))).2

#print axioms short_path
end TwoReads
