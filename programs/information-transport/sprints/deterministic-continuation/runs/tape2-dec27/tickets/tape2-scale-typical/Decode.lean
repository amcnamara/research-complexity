import Loss

/-! Encoding a circuit by equations on the positive set.
  The dictionary is supplied with its on-set correctness, not with
  any guarantee on other addresses. The decoder sees argument keys
  and the separating sample, not the trace or the output of a key. -/
namespace Positive
open LateBlock
variable {α ι : Type} {P : Wire α → Prop} {f : Wire α}

abbrev Key (ι : Type) := Op × ι × ι

structure Book (α ι : Type) where
  label : Wire α → ι
  rep : ι → Wire α
  sample : List α

variable (b : Book α ι)

def eval (k : Key ι) : Wire α :=
  gate k.1 (b.rep k.2.1) (b.rep k.2.2)

def matchesKey (k : Key ι) (i : ι) :=
  ∀ x ∈ b.sample, eval b k x = b.rep i x

def Holds (k : Key ι) (x : α) :=
  ∀ i, matchesKey b k i → eval b k x = b.rep i x

def Correct (f : Wire α) (xs : List (Wire α)) (P : Wire α → Prop) :=
  ∀ w, Has P xs w → ∀ x, f x = true → b.rep (b.label w) x = w x

def Inputs (P : Wire α → Prop) (x : α) :=
  ∀ w, K w ∨ P w → b.rep (b.label w) x = w x

def Distinguishes :=
  ∀ i j, (∀ x ∈ b.sample, b.rep i x = b.rep j x) → i = j

def Pass (P : Wire α → Prop) (out : ι) (keys : List (Key ι)) (x : α) :=
  Inputs b P x ∧ (∀ k ∈ keys, Holds b k x) ∧ b.rep out x = true

theorem applyGate {a a' d d' : Wire α} {x : α} (o : Op)
    (l : a x = a' x) (r : d x = d' x) :
    gate o a d x = gate o a' d' x := by
  cases o <;> simp [gate,l,r]

theorem uniqueMatch (sep : Distinguishes b) {i j : ι} {k : Key ι}
    (a : matchesKey b k i) (d : matchesKey b k j) : i = j :=
  sep i j (fun x hx => (a x hx).symm.trans (d x hx))

/-- One key per gate, with uniquely recoverable labels. Only membership
    in the key set is tested. This works for repeated keys, shared gates
    and unary gates recorded with equal arguments. -/
theorem recordKeys {xs : List (Wire α)} (tr : Trace P xs)
    (good : Correct b f xs P) (pos : ∀ x ∈ b.sample, f x = true)
    (sep : Distinguishes b) :
    ∃ keys : List (Key ι), keys.length = xs.length ∧
      (∀ k ∈ keys, ∃ i, matchesKey b k i) ∧
      (∀ x, f x = true → ∀ k ∈ keys, Holds b k x) ∧
      (∀ x, Inputs b P x → (∀ k ∈ keys, Holds b k x) →
          ∀ w, Has P xs w → b.rep (b.label w) x = w x) := by
  induction tr with
  | nil =>
    refine ⟨[], rfl, by simp, by simp, ?_⟩
    intro x h _ w hw
    apply h w
    simpa [Has] using hw
  | @add xs a d o _ ha hd _ ih =>
    let g := gate o a d
    let key : Key ι := (o, b.label a, b.label d)
    have prev : Correct b f xs P := fun w hw => good w (available hw _)
    obtain ⟨keys,len,possible,valid,read⟩ := ih prev
    have eq : ∀ x, f x = true → eval b key x = b.rep (b.label g) x := by
      intro x hx
      exact (applyGate o (prev a ha x hx) (prev d hd x hx)).trans
        (good g (.inr (.inr (List.mem_cons_self ..))) x hx).symm
    have m : matchesKey b key (b.label g) := fun x hx => eq x (pos x hx)
    refine ⟨key :: keys, by simp [len], ?_, ?_, ?_⟩
    · intro k hk
      rcases List.mem_cons.mp hk with rfl | old
      · exact ⟨_,m⟩
      · exact possible k old
    · intro x hx k hk
      rcases List.mem_cons.mp hk with rfl | old
      · intro i hi
        rw [uniqueMatch b sep hi m]
        exact eq x hx
      · exact valid x hx k old
    · intro x inp pass w hw
      have aux := read x inp (fun k hk => pass k (List.mem_cons_of_mem _ hk))
      rcases hw with h | h | h
      · exact inp _ (.inl h)
      · exact inp _ (.inr h)
      · rcases List.mem_cons.mp h with rfl | old
        · exact (pass key (List.mem_cons_self ..) _ m).symm.trans
            (applyGate o (aux _ ha) (aux _ hd))
        · exact aux _ (.inr (.inr old))

theorem decode {xs : List (Wire α)} (tr : Trace P xs) (out : Has P xs f)
    (good : Correct b f xs P) (pos : ∀ x ∈ b.sample, f x = true)
    (sep : Distinguishes b) :
    ∃ keys : List (Key ι), keys.length = xs.length ∧
      ∀ x, Pass b P (b.label f) keys x ↔ f x = true := by
  obtain ⟨keys,len,_,valid,read⟩ := recordKeys b tr good pos sep
  refine ⟨keys,len,fun x => ⟨?_,?_⟩⟩
  · rintro ⟨inp,pass,one⟩
    exact (read x inp pass f out).symm.trans one
  · intro hx
    refine ⟨?_,valid x hx,(good f out x hx).trans hx⟩
    intro w hw
    exact good w (hw.imp_right Or.inl) x hx

theorem unordered {out : ι} {l r : List (Key ι)}
    (eq : ∀ k, k ∈ l ↔ k ∈ r) (x : α) :
    Pass b P out l x ↔ Pass b P out r x := by
  simp only [Pass,eq]

#print axioms Positive.uniqueMatch
#print axioms Positive.recordKeys
#print axioms Positive.decode
#print axioms Positive.unordered
end Positive
